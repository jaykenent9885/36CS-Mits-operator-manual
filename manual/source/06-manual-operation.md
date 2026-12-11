# 6. Manual Operation

## 6.1 Safety Devices and Warm-Up

### 6.1.1 Safety Devices

![Safety device locations](images/fig-6-1-1-safety-devices.png){width=85%}

| No. | Device | Function | Location |
|:---:|:------------------------|:-----------------------------|:----------------|
| 1 | Pressure switch | Monitors hydraulic system pressure | Left / right side |
| 2 | Chuck interlock device (proximity switches) | Confirms that the workpiece is gripped | Rear of hydraulic cylinder |
| 3 | Lubrication float switch | Monitors lubricating oil level | Front side |
| 4 | Front door | Prevents chips and coolant from splashing out | Front side |
| 5 | Door interlock switch | Monitors door position | Above the front door |
| 6 | Emergency stop button | Stops operation in an emergency | Operation panel |
| 7 | Lubrication alarm lamp | Indicates low lubricating oil | Operation panel |

### 6.1.2 Warm-Up

Operating the machine without warming it up after a long shutdown can cause faults or damage. Warm up the machine every day before operation to maintain a long machine life.

**Warm-up procedure**

1. Time: 10 minutes minimum.
2. Spindle speed (10 minutes at each step): 20% → 50% → 80% → full speed.
3. Slide movement: full stroke on each axis.
4. Coolant: run if necessary.

## 6.2 Operation Panel Switches and Buttons

![Operation panel layout](images/fig-6-2-operation-panel.png){width=70%}

### 6.2.1 Controller Power and Operation Switches

![Power buttons](images/p621-power.png){width=45%}

| Control | Name | Function |
|:------------:|:--------|:----------------------------------------------------|
| ![](images/p621-on.png){width=0.45in} | Power ON | Turns on the CRT (display) power. The controller starts when this button is pressed. |
| ![](images/p621-off.png){width=0.45in} | Power OFF | Shuts down the machine power. The controller turns off immediately when this button is pressed. |

![Power Reset, Door Reset, and Enable buttons](images/p621-group.png){width=40%}

| Control | Name | Function |
|:----------:|:-----------------|:---------------------------------------------|
| ![](images/p621-reset.png){width=0.6in} | Power Reset | After this button is pressed, the machine can be operated (all axes and the main and sub-spindles can be moved). |
| ![](images/p621-door.png){width=0.6in} | Door Lock Open / Reset | When this button is on, the operator can open the door, which is protected by a safety interlock. |
| ![](images/p621-enable.png){width=0.6in} | Enable (optional, CE mode) | When the safety door is open, press and hold this button to move the axes or operate the machine manually. |

![Mode switch and Edit key](images/p621-keys.png){width=40%}

| Control | Name | Function |
|:----------:|:----------------|:---------------------------------------------|
| ![](images/p621-mode.png){width=0.9in} | Mode Switch (CE mode) | **OPERATOR:** enables the switches on the Automatic side. **SETTER:** enables the switches on the Manual side. |
| ![](images/p621-dial-operator.png){width=1.4in} | Function dial in OPERATOR mode | Automatic-side positions are available. |
| ![](images/p621-dial-setter.png){width=1.4in} | Function dial in SETTER mode | Manual-side positions are available. |
| ![](images/p621-edit-key.png){width=0.7in} | Edit Key | Enables or disables program editing. |
| ![](images/p621-jog.png){width=1.3in} | Axis Jog Buttons | In JOG mode, press the positive (+) or negative (−) button for an axis to move it in that direction. Use the System Select button ![](images/p621-sys-select-small.png){width=0.3in} to choose $1 or $2. |
| ![](images/p621-sys-select.png){width=1.3in} | $1 / $2 Select | When $1 is selected, the CNC executes only the main-spindle program. When $2 is selected, the CNC executes only the sub-spindle program. |
| ![](images/p621-mpg.png){width=0.8in} | MPG Handwheel | Moves an axis manually when the mode select switch is set to X, Z, C, or Y. |
| ![](images/p621-feed-hold.png){width=0.8in} | Feed Hold | Suspends all axis feed. The spindles and live tools keep turning. Press **CYCLE START** to resume machine movement. |
| ![](images/p621-cycle-start.png){width=0.8in} | Cycle Start | Starts MDI and Auto programs. |

### 6.2.2 Emergency Stop, Indicator Lamps, and Mode Selection

| Control | Name | Function |
|:--------------:|:-----------|:-----------------------------------------------|
| ![](images/p622-emg.png){width=0.8in} | Emergency Stop | Stops all movement and removes power from the motors and drives. |
| ![](images/p622-mc-alm.png){width=0.45in} | MC ALM | Machine alarm indicator. |
| ![](images/p622-nc-alm.png){width=0.45in} | NC ALM | Control unit alarm indicator. |
| ![](images/p622-lub-low.png){width=0.45in} | LUB LOW | Low lubrication indicator. |

![Handle (axis select) dial and Function (mode select) dial](images/p622-dials.png){width=55%}

| Control | Name | Function |
|:-----------:|:----------------|:---------------------------------------------|
| ![](images/p622-handle.png){width=0.8in} | Handle (axis select) | Manual mode: selects the X, Y, Z, or C axis. |
| ![](images/p622-function.png){width=1.3in} | Function (mode select) | Selects the operating mode. The positions are described in the table below. |

| Position | Mode | Description |
|:-----------|:-----------|:--------------------------------------------------|
| JOG | Jog mode | Moves the axes without a program, using the axis direction buttons. |
| M.D.I. | Manual Data Input | Allows programs to be entered and edited on the MDI screen. |
| MEM. | Memory | Executes the program of one system only. |
| AUTO | Automatic | Executes the part program stored in the control memory. |
| EDIT | Edit | Edit mode (functional on Fanuc controls only). |
| HANDLE (×1, ×10, ×100) | Manual control | MPG (handwheel) feed control at the selected increment. |
| ZRN. | Zero return | Moves the selected axis to the zero (home) position. |

**Override dials**

![Rapid/feed rate override and spindle override](images/p622-overrides.png){width=60%}

| Control | Name | Function |
|:-----------:|:-------------|:------------------------------------------------|
| ![](images/p622-feed-ovr.png){width=0.9in} | Feed Rate Override | Overrides the programmed feed rate from 0% to 150% in increments of 10%. |
| ![](images/p622-rapid-ovr.png){width=0.9in} | Rapid Override | Overrides the programmed rapid rate at 0%, 25%, 50%, or 100%. |
| ![](images/p622-spindle-ovr.png){width=0.9in} | Spindle Override | Overrides the programmed main-spindle speed from 50% to 120% in increments of 10%. |

### 6.2.3 Machining Function Selection

![Machining function buttons](images/p623-group.png){width=45%}

| Control | Name | Function |
|:-----------:|:------------|:-------------------------------------------------|
| ![](images/p623-mpg-sim.png){width=0.8in} | MPG Simulation | Lets the operator check NC program operation by advancing the program with the MPG handwheel. The function can be turned on or off at any time. |
| ![](images/p623-single-block.png){width=0.8in} | Single Block | Executes only one block of the program each time **CYCLE START** is pressed. |
| ![](images/p623-optional-stop.png){width=0.8in} | Optional Stop | Determines whether the program stops at M01. When this function is ON, the CNC changes from busy to feed hold at each M01. |
| ![](images/p623-continual.png){width=0.8in} | Continual Function | When the program reaches M30, the CNC returns to the first line and starts the program again. |
| ![](images/p623-option-skip.png){width=0.8in} | Optional Skip | When this function is ON, the CNC does not execute blocks that begin with "/". When it is OFF, those blocks are executed. |
| ![](images/p623-dry-run.png){width=0.8in} | Dry Run | Must be OFF for normal operation. When active, programmed feed rates are ignored and cutting moves are made at the jog feed rate. |
| ![](images/p623-cutting-check.png){width=0.8in} | Cutting Check | Pauses the cutting process for inspection. Press again to resume. |
| ![](images/p623-auto-power-off.png){width=0.8in} | Auto Power OFF | Turns the machine off automatically when the program ends, an alarm occurs, or the part count is reached. |

### 6.2.4 Auxiliary Function Buttons

![Auxiliary function buttons](images/p624-group.png){width=45%}

| Control | Name | Function |
|:----------:|:------------------|:--------------------------------------------|
| ![](images/p624-collet.png){width=1.0in} | Main / Sub-Spindle Collet Open/Close | When the light is on, the CNC opens the spindle collet chuck. When the light is off, the CNC closes the collet chuck. |
| ![](images/p624-work-light.png){width=0.8in} | Work Light | Turns the work light on or off. |
| ![](images/p624-part-catcher.png){width=0.8in} | Part Catcher | Moves the part catcher forward. Press again to move it back. |
| ![](images/p624-part-ejector.png){width=0.8in} | Part Ejector | With ![](images/p624-select-icon.png){width=0.3in} selected (on), press this button to move the part ejector forward. |
| ![](images/p624-part-conveyor.png){width=0.8in} | Part Conveyor | Turns the part conveyor on or off. |
| ![](images/p624-bar-feeder.png){width=0.8in} | Bar Feeder Offline | When the light is on, the CNC ignores the bar feeder signal and the machine can run on its own. |
| ![](images/p624-chip-conveyor.png){width=1.0in} | Chip Conveyor | Turns the chip conveyor on or off (REV / FOR). |

### 6.2.5 Coolant, Air, and System Selection

![Coolant, air, and system selection buttons](images/p625-group.png){width=45%}

| Control | Name | Function |
|:-----------:|:----------------|:---------------------------------------------|
| ![](images/p625-coolant.png){width=1.0in} | Coolant ($1 / $2) | Turns the coolant for each system on or off. |
| ![](images/p625-coolant-sub.png){width=0.8in} | CTS | Turns coolant-through for the sub-spindle on or off. |
| ![](images/p625-air.png){width=1.0in} | Air ($1 / $2) | Turns the air blow at the side of each spindle on or off. |
| ![](images/p625-air-sub.png){width=0.8in} | SP. AIR | Turns the air blow through the sub-spindle on or off. |
| ![](images/p625-spindle-switch.png){width=0.8in} | Main Spindle / Sub-Spindle Switch | In MDI mode, when this light is on, manual operations apply to the sub-spindle (sub-spindle axis movement, sub-spindle CW/CCW, and sub-spindle live tooling). When the light is off, they apply to the main spindle (main-spindle axis movement, main-spindle CW/CCW, and main-spindle live tooling). |

### 6.2.6 Spindle and Milling Function Buttons

![Spindle and milling function buttons](images/p626-group.png){width=45%}

| Control | Name | Function |
|:-----------:|:--------------|:-----------------------------------------------|
| ![](images/p626-spindle.png){width=1.1in} | Spindle CW / Stop / CCW | In JOG mode with the guard doors closed, rotates the spindle clockwise, stops it, or rotates it counterclockwise. |
| ![](images/p626-spindle-off.png){width=0.8in} | Spindle OFF (Brake) | When this function is ON, the spindle is stopped with a brake. |
| ![](images/p626-a1.png){width=0.8in} | A1 Live Tool CW | Turns on the A1-axis cross-side live tooling device. |
| ![](images/p626-b1.png){width=0.8in} | B1 Live Tool CW | Turns on the B1-axis front-side live tooling device. |
| ![](images/p626-b2.png){width=0.8in} | B2 Live Tool CW | Turns on the B2-axis front-side live tooling device. |
| ![](images/p626-c-jog.png){width=0.8in} | SP. JOG | Jogs the spindle in C-axis mode. |
| ![](images/p626-c-axis.png){width=0.8in} | C AXIS | Switches the main spindle or sub-spindle to C-axis control. |

## 6.3 Powering On the Machine

**Start-up procedure**

1. Check inside and outside the machine for obstacles, and remove any you find.
2. Check that all doors are closed and all panels are fitted.
3. Press the **Power ON** switch.

   ![Power ON](images/fig-6-3-power-on.png){width=1.3in}

4. When the screen is displayed, release the emergency stop button, and press the **Power Reset** key ![](images/fig-6-3-reset-key.png){width=0.4in} to start.
5. Set the mode selection switch to manual and home-position return (ZRN) mode.
6. Press each axis's **+** key to perform home-position return. When the indicator lamp for an axis lights, home-position return for that axis is complete.

## 6.4 Stopping the Machine

**Shut-down procedure**

1. Move each axis to the middle of its travel, and make sure the spindles and axes are not moving.
2. Press the emergency stop switch.
3. Turn off the controller power.

   ![Power OFF](images/fig-6-4-power-off.png){width=1.3in}

4. Turn off the machine power.
5. Turn off the external power source.

## 6.5 Loading the Workpiece

Make sure the machine power is on and the machine is ready.

1. Open the chuck by one of the following methods:
   - In MDI or Auto mode, enter:
     - `M10` — left chuck close; `M11` — left chuck open
     - `M210` — right chuck close; `M211` — right chuck open
   - In manual mode, press the **Chuck 1** or **Chuck 2** button.
2. Insert the workpiece and close the chuck to hold it.

## 6.6 Unloading the Workpiece

Make sure the axes and rotary motors will not cause a collision or interference.

Unload the part by opening the chuck and removing it by hand, or by using the part collector. To use the part collector, use an M-code in MDI or Auto mode, or the button on the operation panel.

The part collector can catch parts up to Ø36 mm in diameter, less than 150 mm long, and weighing less than 4 kg.
