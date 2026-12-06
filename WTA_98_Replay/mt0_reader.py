"""Read original FineSim/HSPICE ASCII or CSV measurement tables without editing them."""
from __future__ import annotations
import csv
import hashlib
import math
import re
from pathlib import Path


def sha256(path):
    digest = hashlib.sha256()
    with Path(path).open('rb') as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def spice_float(token):
    token = token.strip().strip(',')
    try:
        value = float(token.replace('D', 'e').replace('d', 'e'))
    except ValueError:
        match = re.fullmatch(r'([+-]?(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?)(meg|[fpnumkgt])', token, re.I)
        if not match:
            raise ValueError('Invalid or failed native measurement token: ' + repr(token))
        factors = {'f':1e-15, 'p':1e-12, 'n':1e-9, 'u':1e-6, 'm':1e-3,
                   'k':1e3, 'meg':1e6, 'g':1e9, 't':1e12}
        value = float(match.group(1)) * factors[match.group(2).lower()]
    if not math.isfinite(value):
        raise ValueError('Nonfinite native measurement: ' + repr(token))
    return value


def read_mt0(path):
    path = Path(path)
    text = path.read_text(encoding='utf-8-sig', errors='strict')
    useful = []
    metadata = []
    for line in text.splitlines():
        s = line.strip()
        if not s:
            continue
        if s.startswith('$') or s.upper().startswith('.TITLE'):
            metadata.append(s)
            continue
        # FineSim may place the closing title quote on its own line.
        if s in ("'", '"'):
            continue
        useful.append(s)
    if not useful:
        raise ValueError('No native measurement data in ' + str(path))
    if ',' in useful[0]:
        raw_rows = list(csv.reader(useful))
        header = [token.strip().lower() for token in raw_rows[0] if token.strip()]
        raw_values = [[token.strip() for token in row if token.strip()] for row in raw_rows[1:]]
        assert all(len(row) == len(header) for row in raw_values), 'Native CSV shape mismatch'
    else:
        header = []
        value_tokens = []
        ready = False
        for line in useful:
            tokens = line.split()
            if not ready:
                header.extend(token.lower() for token in tokens)
                ready = 'alter#' in header
            else:
                value_tokens.extend(tokens)
        if not ready:
            raise ValueError('No alter# measurement-header terminator: ' + str(path))
        if len(value_tokens) % len(header):
            raise ValueError('Native table shape mismatch: %d values / %d columns' % (len(value_tokens),len(header)))
        raw_values = [value_tokens[start:start+len(header)] for start in range(0,len(value_tokens),len(header))]
    if len(set(header)) != len(header):
        raise ValueError('Duplicate native measurement names')
    rows = [dict(zip(header, map(spice_float, row))) for row in raw_values]
    if not rows:
        raise ValueError('Native measurement file has no data rows')
    return {'source':str(path.resolve()), 'sha256':sha256(path), 'metadata':metadata,
            'column_count':len(header), 'row_count':len(rows), 'columns':header, 'rows':rows}


def read_labels(path, expected_n=None):
    path = Path(path)
    with path.open(encoding='utf-8-sig', newline='') as handle:
        rows = list(csv.DictReader(handle))
    if expected_n is not None:
        assert len(rows) == expected_n, 'Unexpected label denominator'
    labels = []
    for index,row in enumerate(rows):
        assert int(row['sample_index']) == index, 'Labels are not in original sample order'
        label = int(row['label'])
        assert 0 <= label <= 9
        labels.append(label)
    return labels


def score(outputs, target):
    assert len(outputs) == 10 and all(math.isfinite(value) for value in outputs)
    other = outputs[:target] + outputs[target+1:]
    maximum = max(outputs)
    predicted = outputs.index(maximum)  # Same deterministic exact-tie policy as the existing reports.
    return {'target':target, 'predicted':predicted,
            'strict_target':outputs[target] >= .9 and max(other) < .1,
            'onehot_target':outputs[target] > .5 and max(other) < .5,
            'argmax_target':predicted == target,
            'target_output_V':outputs[target], 'max_nontarget_V':max(other),
            'number_above_0p5':sum(value > .5 for value in outputs),
            'argmax_tie':sum(value == maximum for value in outputs)>1}
