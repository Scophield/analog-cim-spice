# A Pipelined Analog Compute-in-Memory DNN Inference Accelerator with Hardware Variability Compensation

SPICE netlists, input stimuli, and expected output samples for two separate simulations: DNN inference and winner-take-all (WTA) replay.

## [DNN_netlist_with_input_stimuli](DNN_Level_Shifter/)

1. [SPICE netlist and input stimuli](DNN_Level_Shifter/dnn_netlists.zip): DNN netlists with input level shifters and their input stimuli.
2. [simulation results by authors](DNN_Level_Shifter/dnn_expected_output.csv): sample times, labels, and ten DNN output voltages.

## [WTA_netlist_with_input_stimuli](WTA_500_Replay/)

3. **SPICE netlist and input stimuli:** [WTA netlist](WTA_500_Replay/wta_replay.sp) and [input stimuli](WTA_500_Replay/actual_500_proposed.sp) for the standalone WTA replay.
4. [simulation results by authors](WTA_500_Replay/wta_expected_output.csv): sample times, labels, and ten WTA output voltages.

Save the [PTM 32-nm HP model](https://mec.umn.edu/ptm) as `32nm_HP.pm` beside each netlist before running it. Use the supplied WTA stimulus file for the WTA replay.
