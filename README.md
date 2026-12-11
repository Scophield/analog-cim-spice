Here, I upload four files to help readers reproduce the SPICE simulations described in the paper. The simulations are organized into two steps: deep neural network (DNN) inference and winner-take-all (WTA) classification. Each step has two files: a ZIP archive containing the SPICE netlist and input stimuli, and a CSV file containing the authors’ simulation results for reference. The 500 input samples are ordered from 0 through 9, with this sequence repeated 50 times.

## Step 1: DNN inference

Apply the supplied input stimuli to the DNN netlist in File 1 and run the SPICE simulation. Compare the ten DNN output voltage waveforms with File 2, which gives the voltage in volts for each output at every 1 ns time step. The time column is in seconds.

1. [SPICE netlist and input stimuli](DNN_netlist_with_input_stimuli/SPICE%20netlist%20and%20input%20stimuli.zip)
2. [Simulation results by authors](DNN_netlist_with_input_stimuli/simulation%20results%20by%20authors.csv)

## Step 2: WTA classification

The WTA circuit takes the ten DNN output voltage waveforms as its inputs. File 3 includes the same waveforms as File 2 in SPICE input format, ready to use with the WTA netlist. Compare the ten WTA output voltages with the authors’ results at the sample times listed in File 4.

3. [SPICE netlist and input stimuli](WTA_netlist_with_input_stimuli/SPICE%20netlist%20and%20input%20stimuli.zip)
4. [Simulation results by authors](WTA_netlist_with_input_stimuli/simulation%20results%20by%20authors.csv)

Before running either step, extract the corresponding ZIP archive and save the [PTM 32-nm HP model](https://mec.umn.edu/ptm) as `32nm_HP.pm` in the same directory as the netlist.
