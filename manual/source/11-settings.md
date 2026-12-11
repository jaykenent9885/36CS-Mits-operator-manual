# 11. Machine Settings

## 11.1 PLC Switches

The **Name** column shows each switch exactly as it appears on the control screen.

| No. | Name | Description |
|:----:|:---------------|:------------------------------------------------------|
| 1 | `CHUCK HOLD` | Retains the chuck clamp/unclamp state. |
| 5 | `AUPO VALID` | Enables the automatic power-off function. |
| 6 | `MANUAL G1*10` | Manual mode: jog speed is 10 times faster. |
| 7 | `CE KEY VALID` | CE mode: enables the mode switch key. |
| 8 | `BAR FEEDER ON` | Turns the bar feeder function on. |
| 9 | `M. Chuck. OP. Bar` | Machine-to-bar-feeder chuck open signal. |
| 10 | `M0/M1 SP.STOP` | Stops the spindle when M00 or M01 is read. |
| 15 | `M0/M1 LIGHT ON` | Turns the yellow light on when M00, M01, or M30 is read. |
| 16 | `LIGHT AUTO OFF` | Light-off timer set by Pr. 16095 (T95). |
| 18 | `SWITCH KEEP ON` | Panel switches retain their state through power off/on. |
| 20 | `CVY TIMER ON` | Chip conveyor timer control: on time set by Pr. #16091 (T91), off time set by Pr. 16090 (T90). |
| 21 | `AIR ALARM` | Enables the air pressure alarm. |
| 22 | `WORK COUNTER` | Enables the part counter; the machine stops when the count is reached. |
| 30 | `T LIFE VALID` | Enables tool life management (set Pr. 1103 to 1). |
| 31 | `FUNCTION RESET` | Allows the L switch settings to be changed. |

## 11.2 L Switches

| Item | Description | Default | Setting 0 | Setting 1 | Remarks |
|:----|:-----------------------------------------|:----:|:--------|:------------|:----|
| L7 | Signal light style | 0 | Single rotation | 3-layer flash | |
| L9 | X1-axis homing direction | 0 | Positive | Negative | |
| L10 | At M30 or automatic power-off, automatically enter single-block mode | 0 | No | Yes | |
| L12 | M31/M231 spindle speed limit | 1 | Unlimited | Limited | Pr. 18002 |
| L13 | Show alarm when chuck is unclamped | 1 | No alarm | Show alarm | |
| L14 | Pneumatic gauge connection | 0 | NC | NO | |
| L15 | Hydraulic pressure gauge | 1 | No | Yes | |
| L16 | X2-axis homing direction | 0 | Positive | Negative | |
| L17 | Y1-axis homing direction | 0 | Positive | Negative | |
| L19 | Clamp signal direction | 0 | Normal | Reverse | |
| L20 | Z1-axis homing direction | 0 | Positive | Negative | |
| L21 | Z2-axis homing direction | 0 | Positive | Negative | |
| L23 | Lube level valve | 0 | NO | NC | |
| L24 | Lube pressure valve | 0 | No | Yes | |
| L29 | External part counter (Y260) | 0 | No | Yes | |
| L30 | Chuck #1 & #2 clamp signal check | 1 | No | Yes | |
| L31 | Chuck #1 & #2 unclamp signal check | 1 | No | Yes | |
| L32 | Chuck #1 & #2 pressure signal check | 0 | No | Yes | |
| L35 | Safety door sensor (right and rear) | 1 | No | Yes | |
| L36 | Door interlock (2) | 0 | No | Yes | |
| L37 | Door interlock (1) | 1 | No | Yes | |
| L38 | Door interlock signal | 0 | B | A | |
| L40 | B1 gear type setting | 0 | SY2-42E, CB | 20B | |
| L48 | Coolant tank level gauge | 1 | B | A | |
| L49 | Oil mist lubricator level gauge | 1 | B | A | |
| L50 | Cs-axis control | 1 | No | Yes | |
| L51 | C1 & C2 brake | 0 | No | Yes | |
| L52 | Chip conveyor after RESET is pressed | 0 | Stop | Keep running | |
| L56 | Oil chiller signal | 1 | A | B | |
| L68 | Part pusher requires sub-spindle stop | 1 | Not required | Spindle must be stopped | |
| L70 | Part collector and part conveyor | 1 | No | Yes | |
| L74 | Tool probe | 0 | No | Yes | |
| L75 | Part collector up/down alarm | 1 | No | Yes | |
| L80 | $1/$2 button active while program is running | 0 | Yes | No | |
| L83 | Bar feeder function | 0 | No | Yes | |
| L88 | Show type | 1 | No | Yes | |
| L90 | Spindle thermal resistor alarm | 0 | No | Yes | |
| L91 | Axis thermal resistor alarm | 0 | No | Yes | |
| L92 | Axis interference function | 0 | Yes | No | |
| L93 | Tool-off detection | 1 | Yes | No | |
| L120 | System 2 | 1 | No | Yes | |
