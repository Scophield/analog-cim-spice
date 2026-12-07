# A Pipelined Analog Compute-in-Memory DNN Inference Accelerator with Hardware Variability Compensation

- **DNN with input level shifters (98.0%):** [SPICE netlist and input stimuli](DNN_Level_Shifter/dnn_netlists.zip), [expected output samples](DNN_Level_Shifter/dnn_expected_output.csv).
- **WTA replay (96.6%):** [SPICE netlist](WTA_500_Replay/wta_replay.sp), [input stimuli](WTA_500_Replay/actual_500_proposed.sp), [expected output samples](WTA_500_Replay/wta_expected_output.csv). Use the supplied WTA stimuli for this replay.

Save the [PTM 32-nm HP model](https://mec.umn.edu/ptm) as `32nm_HP.pm` beside each netlist before running it.
