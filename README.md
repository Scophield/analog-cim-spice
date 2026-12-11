Five files are uploaded to help readers reproduce the SPICE simulation results described in the paper. The simulations are organized into two steps: (1) deep neural network (DNN) inference and (2) winner-take-all (WTA) classification. 

## Step 1: DNN inference

Two files are necessary in Step 1. File 1 (ZIP archive) contains the SPICE netlist and input stimuli. The 500 input samples are ordered from 0 through 9 in the input stimuli, with this sequence repeated 50 times. 
File 2 (csv file) contains the authors’ simulation results for reference. 

1. [SPICE netlist and input stimuli](DNN_netlist_with_input_stimuli/SPICE%20netlist%20and%20input%20stimuli.zip)
2. [Simulation results by authors](DNN_netlist_with_input_stimuli/simulation%20results%20by%20authors.csv)

## Step 2: WTA classification

File 3 is the netlist of the WTA circuit. Its input stimuli are the output results of the Step 1 simulation (format must be transformed from csv file to input stimuli style). If readers wish to run Step 2 directly without performing Step 1, they can use the Step 1 simulation results by authors. File 4 is the authors' simulation results for reference. To reproduce File 4, use the corresponding input stimuli bundled with File 3.

3. [SPICE netlist](WTA_netlist_with_input_stimuli/SPICE%20netlist%20and%20input%20stimuli.zip)
4. [Simulation results by authors](WTA_netlist_with_input_stimuli/simulation%20results%20by%20authors.csv)

## Transistor model

The File 5 is SPICE MOSFET model of 32nm technology.

5. [SPICE model](32nm_HP.pm)
