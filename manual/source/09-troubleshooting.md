# 9. Troubleshooting

The table below lists the PLC alarms. The **Alarm message** column shows the text exactly as it appears on the control screen. Signal addresses (for example, X15) are PLC input signals that can be checked on the PLC diagnosis screen.

| No. | PLC I/F | Alarm message | Action | Check |
|:---:|:----:|:----------------|:---------------------|:-----------------------------|
| 1 | A1 (F1) | `HYD MOTOR OVERLOAD` | Check the hydraulic motor and reset the overload relay. | (1) Motor or pipe jammed. (2) Check and reset the overload relay; check the motor current. (3) Overload relay signal X15. |
| 2 | A2 (F2) | `HYD PRESSURE ALARM` | Check the hydraulic unit and the power line phase. | (1) Hydraulic pressure signal X12. |
| 3 | A3 (F3) | `DOOR INTERLOCK 1&2 ALARM` | Close the door before operating. | (1) Insert the safety lock key, then run the program (signals X0D/X0E). |
| 4 | A4 (F4) | `OIL MIST LEVEL LOW` | Check the oil mist level. | (1) Oil mist lubricator level low (signal X03). |
| 6 | A6 (F6) | `TOOL BROKEN` | Replace the tool. | (1) Tool life reached. Change the tool or modify the M92 command. |
| 7 | A7 (F7) | `Barfeeder Not Ready` | — | (1) Bar feeder auto signal X28. |
| 8 | A8 (F8) | `COOLANT TANK LEVEL LOW` | Check the coolant tank level. | (1) Level sensor signal X08. |
| 9 | A9 (F9) | `COOLANT MOTOR OVERLOAD` | Check the coolant motors and reset the overload relay. | (1) Pump or pipe jammed. (2) Check and reset the overload relay; check the motor current. (3) Overload relay signal X16. |
| 10 | A10 (F10) | `TLM ARM EXTEND/RETRACT NOT OK` | Check the TLM unit and the extend/retract limit switches. | (1) Tool probe extend/retract sensor signal incorrect. |
| 11 | A11 (F11) | `BAR FEEDRER ALARM` | Refer to the bar feeder manual. | (1) Bar feeder alarm signal X24. |
| 12 | A12 (F12) | `SPINDLE NOT STOP` | The chuck cannot be unclamped. | (1) Stop spindle 1 first, then open the chuck. |
| 13 | A13 (F13) | `SPINDLE SYNC.ING,SPINDLE1 OVERLOAD` | — | (1) Check spindle alignment. |
| 14 | A14 (F14) | `SPINDLE SYNC.ING,SPINDLE2 OVERLOAD` | — | (1) Check spindle alignment. |
| 15 | A15 (F15) | `OIL COOLER UNIT ALARM` | Refer to the oil cooler manual. | (1) Oil cooler alarm signal X1D. |
| 16 | A16 (F16) | `AIR CONDITIONER ALARM` | Refer to the air conditioner manual. | (1) Electrical cabinet air conditioner alarm signal X20. |
| 17 | A17 (F17) | `ROBOT UNIT ALARM` | Refer to the robot manual. | (1) Robot device alarm. |
| 18 | A18 (F18) | `CHUCK 1&2 NOT CLAMP,DON'T CYCLE START!` | Clamp chucks 1 and 2. | (1) Close chucks 1 and 2 first, then run the program. |
| 21 | A21 (F21) | `SYS1 TOOL LIFE OVER` | Replace the $1 tool. | (1) $1 tool life reached. Change the tool or reset the tool life. |
| 22 | A22 (F22) | `SYS2 TOOL LIFE OVER` | Replace the $2 tool. | (1) $2 tool life reached. Change the tool or reset the tool life. |
| 23 | A23 (F23) | `COOLANT 1 MOTOR OVERLOAD` | Check the motors and reset the overload relay. | (1) Check coolant pump 1; reset the overload relay (X16). |
| 24 | A24 (F24) | `COOLANT 2 MOTOR OVERLOAD` | Check the motors and reset the overload relay. | (1) Check coolant pump 2; reset the overload relay (X16). |
| 26 | A26 (F26) | `High Pressure device OVERLOAD` | Check the motors and reset the overload relay. | (1) Check the CTS pump; reset the overload relay (X18). |
| 27 | A27 (F27) | `PARTS CONVEYOR MOTOR OVERLOAD` | Check the motors and reset the overload relay. | (1) Check the part conveyor motor; reset the overload relay. |
| 28 | A28 (F28) | `CVY MOTOR OVERLOAD` | Check the chip conveyor motors and reset the overload relay. | (1) Pump or pipe jammed. (2) Check and reset the overload relay; check the motor current. (3) Overload relay signal X17. |
| 29 | A29 (F29) | `SPINDLE1 BRAKE UNIT TEMP TO HEAT` | Check the spindle 1 brake unit. | (1) Check whether the thermal resistor is overheating. |
| 30 | A30 (F30) | `AXIS BRAKE UNIT TEMP TO HEAT` | Check the servo axis brake unit. | (1) Check whether the thermal resistor is overheating. |
| 31 | A31 (F31) | `CHUCK：#2 CLAMP, PARTS PUSH DON'T OUTPUT!` | Unclamp chuck #2. | (1) Unclamp the $2 chuck first, then activate the part pusher. |
| 32 | A32 (F32) | `LUBE OIL TOO LOW` | Check the lube tank. | (1) Level sensor signal X14. |
| 33 | A33 (F33) | `AIR PRESSURE TOO LOW` | Check the air circuit. | (1) Air pressure gauge signal X07. |
| 34 | A34 (F34) | `CHUCK：#1 NOT CLAMP` | Clamp chuck #1. | (1) Clamp the $1 chuck. |
| 35 | A35 (F35) | `TOOL OVERLOAD` | Replace the tool. | (1) Change the tool or reset the M92 A value. |
| 37 | A37 (F37) | `BEFORE S3 ROTATE, SETTING T31~T35!` | Set T31–T35. | — |
| 38 | A38 (F38) | `SYS1 WORK COUNTER OVER` | Reset the $1 work counter value. | (1) Counter parameter #8002. |
| 39 | A39 (F39) | `X/Z NOT AT ZRN POSITION` | Perform X- or Z-axis zero return (ZRN) before M37. | (1) Move X/Z to the home position. |
| 42 | A42 (F42) | `C1 AXIS LOCK` | Unclamp the C1 axis. | (1) Turn C1 lock off. |
| 43 | A43 (F43) | `C1 AXIS ACTIVE` | Change to spindle mode. | (1) C1 C-axis is on; cancel C-axis mode. |
| 47 | A47 (F47) | `C1 AXIS CL/UCL ALARM` | Check the C1 clamp/unclamp limit switch state. | (1) C1 clamp/unclamp signals X1B/X1C. |
| 48 | A48 (F48) | `C2 AXIS CL/UCL ALARM` | Check the C2 clamp/unclamp limit switch state. | (1) C2 clamp/unclamp signals X19/X1A. |
| 49 | A49 (F49) | `CHUCK CL/UCL ALARM:#1` | Check the chuck #1 clamp/unclamp limit switch state. | (1) Chuck 1 clamp/unclamp signals X1E/X1F. |
| 50 | A50 (F50) | `CHUCK CL/UCL ALARM:#2` | Check the chuck #2 clamp/unclamp limit switch state. | (1) Chuck 2 clamp/unclamp signals X10/X11. |
| 51 | A51 (F51) | `TOOL DETACHMENT ALARM` | Check the tool detachment limit switch state. | (1) Tool-off signal X23. |
| 53 | A53 (F53) | `PARTS PUSH IN/OUT ALARM` | Check the part pusher in/out limit switch state. | (1) Part pusher forward/backward signals X33/X34. |
| 54 | A54 (F54) | `PARTS PUSH NOT AT OUT.POS,CHUCK#2 CAN'T ACT!` | — | Retract the part pusher first. |
| 55 | A55 (F55) | `PARTS CATHER UP/DOWN ALARM` | Check the part catcher up/down limit switch state. | (1) Part catcher signals X35/X36. |
| 56 | A56 (F56) | `Z2 AT INTERFERENCE AREA,X2 MOVE OVER!` | Move the Z2 axis to a safe area. | (1) Move X2/Z2 to a safe position. |
| 57 | A57 (F57) | `X2 AT INTERFERENCE AREA,Z2 MOVE OVER!` | Move the X2 axis to a safe area. | (1) Move Z2/X2 to a safe position. |
| 58 | A58 (F58) | `Z2 AT INTERFERENCE AREA,Y1 MOVE OVER!` | Move the Z2 axis to a safe area. | (1) Move Y1/Z2 to a safe position. |
| 60 | A60 (F60) | `COOLANT 1 FLOW ALARM` | Check the coolant 1 flow switch state. | (1) Flow sensor signal X00. |
| 61 | A61 (F61) | `COOLANT 2 FLOW ALARM` | Check the coolant 2 flow switch state. | (1) Flow sensor signal X01. |
| 62 | A62 (F62) | `CTS FLOW ALARM` | Check the CTS flow switch state. | (1) CTS flow sensor signal X02. |
| 63 | A63 (F63) | `#2:SPINDLE NOT STOP` | Spindle #2 has not stopped; the chuck cannot be unclamped. | (1) Stop spindle 2 first, then unclamp the chuck. |
| 64 | A64 (F64) | `CHUCK NOT CLAMP:#2` | Clamp chuck #2. | (1) Clamp C2. |
| 65 | A65 (F65) | `SYS2 WORK COUNTER OVER` | Reset the $2 work counter value. | (1) Counter parameter #8002. |
| 66 | A66 (F66) | `C2 AXIS LOCK` | Unclamp the C2 axis. | (1) Turn C2 lock off. |
| 67 | A67 (F67) | `C2 AXIS ACTIVE` | Change to spindle mode. | (1) C2 C-axis is on; cancel C-axis mode. |
