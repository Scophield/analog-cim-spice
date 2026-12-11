Here, I upload four files to help readers reproduce the SPICE simulations described in the paper. The simulations are organized into two steps: deep neural network (DNN) inference and winner-take-all (WTA) classification. Each step has two files: a ZIP archive containing the SPICE netlist and input stimuli, and a CSV file containing the authors’ simulation results for comparison. The 500 input samples are ordered by their true digit labels from 0 through 9, with this sequence repeated 50 times.

## Step 1: DNN inference

Apply the supplied input stimuli to the DNN netlist in File 1 and run the SPICE simulation. Record the ten DNN output voltages at the sample times listed in File 2 and compare them with the authors’ results.

1. [SPICE netlist and input stimuli](DNN_netlist_with_input_stimuli/SPICE%20netlist%20and%20input%20stimuli.zip)
2. [Simulation results by authors](DNN_netlist_with_input_stimuli/simulation%20results%20by%20authors.csv)

## Step 2: WTA classification

The WTA circuit takes the ten DNN output voltage waveforms as its inputs. To run this step with the authors’ setup, use the pre-generated input waveform file included with the WTA netlist in File 3. Compare the ten WTA output voltages with the authors’ results at the sample times listed in File 4. File 2 contains sampled reference values for Step 1; the waveform file in File 3 supplies the time-varying inputs for Step 2.

3. [SPICE netlist and input stimuli](WTA_netlist_with_input_stimuli/SPICE%20netlist%20and%20input%20stimuli.zip)
4. [Simulation results by authors](WTA_netlist_with_input_stimuli/simulation%20results%20by%20authors.csv)

Before running either step, extract the corresponding ZIP archive and save the [PTM 32-nm HP model](https://mec.umn.edu/ptm) as `32nm_HP.pm` in the same directory as the netlist.
