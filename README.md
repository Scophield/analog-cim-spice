# A Pipelined Analog Compute-in-Memory DNN Inference Accelerator with Hardware Variability Compensation

SPICE netlists, simulation outputs, and Python programs for calculating classification accuracy.

1. **DNN with input level shifters:** [Netlists](DNN_Level_Shifter/dnn_netlists.zip), [98% pre-WTA waveforms](DNN_Level_Shifter/dnn_output_waveforms.csv), and [scoring script](DNN_Level_Shifter/score_front.py).
2. **WTA replay example:** [WTA_98_Replay](WTA_98_Replay) takes the PWL inputs derived from those waveforms. The LTspice smoke deck checks that the replay runs; it does not report post-WTA accuracy.
3. **Archived WTA result:** [WTA_500_Replay](WTA_500_Replay) retains the original 96.6% result and its own input files from a separate run.

Get the [PTM 32-nm HP model](https://mec.umn.edu/ptm) and save it as `32nm_HP.pm` in the simulation folder. The WTA example holds the final CSV voltages after 10060 ns.

