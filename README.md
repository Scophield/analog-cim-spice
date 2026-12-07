# A Pipelined Analog Compute-in-Memory DNN Inference Accelerator with Hardware Variability Compensation

SPICE netlists, simulation outputs, and Python programs for calculating classification accuracy.

1. **DNN with input level shifters:** [Netlists](DNN_Level_Shifter/dnn_netlists.zip), [DNN output waveforms (98%)](DNN_Level_Shifter/dnn_output_waveforms.csv), and [scoring script](DNN_Level_Shifter/score_front.py).
2. **WTA replay example:** [WTA_500_Replay](WTA_500_Replay) takes the PWL inputs derived from those waveforms. The LTspice smoke deck checks that the replay runs; it does not reproduce the reported WTA accuracy.
3. **WTA output:** [Representative waveforms](WTA_Output/wta_output_waveforms.png) for ten MNIST samples (Fig. 11(b), from the manuscript's simulation). This is a figure, not a full 500-image waveform export or an output of the replay example.

Get the [PTM 32-nm HP model](https://mec.umn.edu/ptm) and save it as `32nm_HP.pm` in the simulation folder. The WTA example holds the final CSV voltages after 10060 ns.

