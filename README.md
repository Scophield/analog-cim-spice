# A Pipelined Analog Compute-in-Memory DNN Inference Accelerator with Hardware Variability Compensation

SPICE netlists, simulation outputs, and accuracy scripts for the two-stage DNN-to-WTA workflow.

Get `32nm_HP.pm` from the [PTM archive](https://mec.umn.edu/ptm) (Bulk CMOS Models → 32 nm → HP) and place a copy in each simulation folder.

1. **DNN:** In [DNN_Level_Shifter](DNN_Level_Shifter), extract `dnn_netlists.zip` and run `dnn_level_shifter.sp`. The archived output waveforms are in `dnn_output_waveforms.csv`.
2. **Proposed WTA (HSPICE):** In [WTA_500_Replay](WTA_500_Replay), run `wta_replay.sp` with the included `actual_500_proposed.sp` replay inputs. The archived decision samples are in `proposed_06.mt0`.

From the repository root, score the archived runs and optionally rebuild the WTA inputs:

```sh
python DNN_Level_Shifter/score_front.py front
python WTA_500_Replay/score_wta.py replay
python WTA_500_Replay/regenerate_pwl.py
```
