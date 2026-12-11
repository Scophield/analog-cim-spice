SPICE netlists, input stimuli, and author simulation results for two separate simulations: DNN inference and winner-take-all (WTA).

## [DNN_netlist_with_input_stimuli](DNN_netlist_with_input_stimuli/)

1. [SPICE netlist and input stimuli](DNN_netlist_with_input_stimuli/SPICE%20netlist%20and%20input%20stimuli.zip): DNN netlists with input level shifters and their input stimuli.
2. [simulation results by authors](DNN_netlist_with_input_stimuli/simulation%20results%20by%20authors.csv): sample times, labels, and ten DNN output voltages.

## [WTA_netlist_with_input_stimuli](WTA_netlist_with_input_stimuli/)

3. [SPICE netlist and input stimuli](WTA_netlist_with_input_stimuli/SPICE%20netlist%20and%20input%20stimuli.zip): the WTA netlist and its input voltage stimuli.
4. [simulation results by authors](WTA_netlist_with_input_stimuli/simulation%20results%20by%20authors.csv): sample times, labels, and ten WTA output voltages.

Extract the ZIP before running the corresponding simulation. Save the [PTM 32-nm HP model](https://mec.umn.edu/ptm) as `32nm_HP.pm` beside each netlist. The WTA netlist uses the stimulus file supplied in the same ZIP.
