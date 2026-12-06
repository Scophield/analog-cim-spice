# Fully Analog ReRAM Compute-in-Memory: DNN-to-WTA SPICE Workflow

This package contains the two-stage sequential simulation workflow for a fully analog ReRAM compute-in-memory neural network accelerator.

## 1. DNN with level-shifted inputs

Extract `DNN_Level_Shifter/dnn_netlists.zip` into `DNN_Level_Shifter/`. Place the PTM 32 nm high-performance model card, named `32nm_HP.pm`, in that directory. The model is not bundled in the public package; obtain it from the [PTM project archive](https://mec.umn.edu/ptm) under **Bulk CMOS Models → 32 nm PTM → HP**. Run `dnn_level_shifter.sp` from that directory with a compatible SPICE simulator (archived front-end: FineSim). The deck includes `pixels_and_clocks.sp`.

`dnn_output_waveforms.csv` has one shared time column in seconds and ten output columns in volts. The original CSV export is also provided for the analysis and conversion scripts. From the repository root:

```text
python DNN_Level_Shifter/score_front.py front
```

The archived 500-input run yields 489/500 (97.8%, rounded to 98% in the manuscript) using argmax.

## 2. Proposed WTA replay

`WTA_500_Replay/actual_500_proposed.sp` is the archived set of ten piecewise-linear inputs generated from the DNN output. Run `wta_replay.sp` from that directory in a compatible SPICE simulator (archived replay: HSPICE) with the same model card copied into the directory. The included `proposed_06.mt0` contains the decision-time measurements, not continuous WTA traces.

```text
python WTA_500_Replay/regenerate_pwl.py
python WTA_500_Replay/score_wta.py replay
```

The first command reconstructs the ten input signals and checks them against the archived input. The second scores the archived WTA measurements: 483/500 (96.6%), using a high threshold of 0.9 V for the target output and a low threshold of 0.1 V for all other outputs.

Shuchao Gao (Scophield)
