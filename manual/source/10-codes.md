# 10. G-Code and M-Code Functions (Mitsubishi Control)

## 10.1 G-Code Functions

G-code list (G-code system Type 6).

| G-code | Group | Description |
|:--------|:----:|:------------------------------------------------------------|
| G00 | 01 | Positioning |
| G01 | 01 | Linear interpolation |
| G02 | 01 | Circular interpolation CW |
| G03 | 01 | Circular interpolation CCW |
| G02.3 | 01 | Exponential interpolation CW |
| G03.3 | 01 | Exponential interpolation CCW |
| G04 | 00 | Dwell |
| G07.1 (G107) | 19 | Cylindrical interpolation |
| G09 | 00 | Exact stop check |
| G10 | 00 | Parameter/compensation data input by program; tool life management data registration |
| G11 | 00 | Parameter/compensation data input by program; tool life management data registration cancel |
| G12.1 (G112) | 19 | Polar coordinate interpolation ON |
| G13.1 (G113) | 19 | Polar coordinate interpolation cancel |
| G17 | 02 | Plane selection X-Y |
| G18 | 02 | Plane selection Z-X |
| G19 | 02 | Plane selection Y-Z |
| G20 | 06 | Inch command |
| G21 | 06 | Metric command |
| G22 | 00 | Soft limit ON |
| G23 | 00 | Soft limit OFF |
| G27 | 00 | Reference position return check |
| G28 | 00 | Automatic reference position return |
| G29 | 00 | Return from reference position |
| G30 | 00 | 2nd, 3rd, and 4th reference position return |
| G30.1 | 00 | Tool change position return 1 |
| G31 | 00 | Skip function / multiple-step skip function 2 |
| G31.1 | 00 | Multiple-step skip function 1-1 |
| G31.2 | 00 | Multiple-step skip function 1-2 |
| G31.3 | 00 | Multiple-step skip function 1-3 |
| G32 | 01 | Thread cutting |
| G34 | 01 | Variable-lead thread cutting |
| G35 | 01 | Circular thread cutting CW |
| G36 | 01 | Circular thread cutting CCW |
| G36 / G37 | 00 | Automatic tool length measurement |
| G40 | 07 | Tool nose radius compensation cancel |
| G41 | 07 | Tool nose radius compensation left |
| G42 | 07 | Tool nose radius compensation right |
| G46 | 07 | Tool nose radius compensation ON |
| G43.1 | 20 | 1st spindle control mode |
| G44.1 | 20 | Selected spindle control mode |
| G47.1 | 20 | All spindles simultaneous control mode |
| G50 | 00 | Coordinate system setting / spindle clamp speed setting |
| G50.2 / G250 | 00 | Polygon machining mode cancel |
| G51.2 / G251 | 00 | Polygon machining mode ON |
| G52 | 00 | Local coordinate system setting |
| G53 | 00 | Machine coordinate system selection |
| G54 | 12 | Workpiece coordinate system selection 1 |
| G55 | 12 | Workpiece coordinate system selection 2 |
| G56 | 12 | Workpiece coordinate system selection 3 |
| G57 | 12 | Workpiece coordinate system selection 4 |
| G58 | 12 | Workpiece coordinate system selection 5 |
| G59 | 12 | Workpiece coordinate system selection 6 |
| G54.1 | 12 | Workpiece coordinate system, 48 sets expanded |
| G61 | 13 | Exact stop check mode |
| G62 | 13 | Automatic corner override |
| G63 | 13 | Tapping mode |
| G64 | 13 | Cutting mode |
| G65 | 00 | User macro call |
| G66 | 14 | User macro modal call A |
| G66.1 | 14 | User macro modal call B |
| G67 | 14 | User macro modal call cancel |
| G68 | 15 | Mirror image for facing tool posts ON, or balance cut mode ON |
| G68.2 | — | B-axis angle machining function |
| G69.1 | — | Cancel B-axis angle machining function |
| G69 | 15 | Mirror image for facing tool posts cancel, or balance cut mode cancel |
| G70 | 09 | Finishing cycle |
| G71 | 09 | Longitudinal rough cutting cycle |
| G72 | 09 | Face rough cutting cycle |
| G73 | 09 | Formed material rough cutting cycle |
| G74 | 09 | Face cut-off cycle |
| G75 | 09 | Longitudinal cut-off cycle |
| G76 | 09 | Compound thread cutting cycle |
| G76.1 | 09 | Two-part system synchronous thread cutting cycle (1) |
| G76.2 | 09 | Two-part system synchronous thread cutting cycle (2) |
| G90 | 09 | Longitudinal cutting fixed cycle |
| G92 | 09 | Thread cutting fixed cycle |
| G94 | 09 | Face cutting fixed cycle |
| G80 | 09 | Fixed cycle for drilling cancel |
| G79 | 09 | Deep-hole drilling cycle 2 |
| G83 | 09 | Deep-hole drilling cycle (Z axis) / small-diameter deep-hole drilling cycle |
| G84 | 09 | Tapping cycle (Z axis) |
| G85 | 09 | Boring cycle (Z axis) |
| G87 | 09 | Deep-hole drilling cycle (X axis) |
| G88 | 09 | Tapping cycle (X axis) |
| G89 | 09 | Boring cycle (X axis) |
| G50.3 | 00 | Workpiece coordinate preset |
| G96 | 17 | Constant surface speed control ON |
| G97 | 17 | Constant surface speed control OFF |
| G98 | 05 | Asynchronous feed (feed per minute) |
| G99 | 05 | Synchronous feed (feed per revolution) |
| G113 | — | Main and sub-spindle synchronization cancel |
| G114.1 | — | Main and sub-spindle synchronization |
| G115 | 00 | Start point designation synchronization, type 1 |
| G116 | 00 | Start point designation synchronization, type 2 |
| G117 | 00 | Miscellaneous function output during axis movement |
| G125 | — | Linear axis synchronization |

## 10.2 M-Code Functions

### Program control

| M-code | Description |
|:-------------|:-----------------------------------------------------------|
| M00 | Program stop |
| M01 | Optional stop |
| M02 | End of program |
| M30 | Program end and rewind |
| M98 | Subprogram call |
| M99 | Return to main program |

### Spindle selection and rotation

::: note
Because each system controls several spindles, use M171–M175 to select the correct machining spindle before commanding rotation. Otherwise, an alarm occurs.
:::

| M-code | Description |
|:----------|:--------------------------------------------------------------|
| M170 | Cancel machining spindle selection |
| M171 | Main spindle as machining spindle |
| M172 | A1 live tool as machining spindle |
| M173 | B1 live tool as machining spindle |
| M174 | Sub-spindle as machining spindle |
| M175 | B2 live tool as machining spindle |
| M103 | $1 main spindle rotate CW |
| M104 | $1 main spindle rotate CCW |
| M105 | $1 main spindle stop |
| M119 | Main spindle orientation |
| M203 | $1 A1 live tool rotate CW |
| M204 | $1 A1 live tool rotate CCW |
| M205 | $1 A1 live tool stop |
| M219 | A1 spindle orientation |
| M303 | $1 B1 live tool rotate CW |
| M304 | $1 B1 live tool rotate CCW |
| M305 | $1 B1 live tool stop |
| M319 | B1 axis orientation |
| M403 | $2 sub-spindle rotate CW |
| M404 | $2 sub-spindle rotate CCW |
| M405 | $2 sub-spindle stop |
| M419 | Sub-spindle orientation |
| M503 | $2 B2 live tool rotate CW |
| M504 | $2 B2 live tool rotate CCW |
| M505 | $2 B2 live tool stop |
| M519 | B2 axis orientation |

### Chuck and C-axis

| M-code | Description |
|:-----|:-------------------------------------------------------------------|
| M10 | Chuck close (clamp). $1: main spindle; $2: sub-spindle |
| M11 | Chuck open (unclamp). $1: main spindle; $2: sub-spindle |
| M19 | $1: main spindle C-axis ON; $2: sub-spindle C-axis ON |
| M20 | $1: main spindle C-axis OFF; $2: sub-spindle C-axis OFF |
| M31 | Chuck unclamp; spindle 1 rotation speed limited to 500 rpm (limit set by Pr. 18002) |
| M32 | Cancel M31 |
| M231 | Chuck unclamp; spindle 2 rotation speed limited to 500 rpm (limit set by Pr. 18002) |
| M232 | Cancel M231 |
| M70 | Cancel the chuck-unclamp rotation speed limit when the spindles are synchronized |
| M71 | Cancel M70 |

### Coolant and air

| M-code | Description |
|:------|:------------------------------------------------------------------|
| M8 | Coolant 1 ON |
| M9 | Coolant 1 OFF |
| M28 | Coolant 2 ON |
| M29 | Coolant 2 OFF |
| M57 | $1: main-spindle-side air blow ON; $2: sub-spindle-side air blow ON |
| M58 | $1: main-spindle-side air blow OFF; $2: sub-spindle-side air blow OFF |
| M236 | Sub-spindle internal air blow ON |
| M237 | Sub-spindle internal air blow OFF |

### Part handling and chip conveyor

| M-code | Description |
|:--------|:----------------------------------------------------------------|
| M59 | Part ejector with sub-spindle internal air blow ON |
| M60 | Part ejector with sub-spindle internal air blow OFF |
| M16 | Part catcher OUT |
| M17 | Part catcher IN |
| M33 | Part conveyor ON |
| M34 | Part conveyor OFF |
| M69 | Part ejector forward |
| M70 | Part ejector backward |
| M37 | Chip conveyor CW |
| M36 | Chip conveyor CCW |
| M38 | Chip conveyor stop |

### Bar feeder

| M-code | Description |
|:--------|:----------------------------------------------------------------|
| M80 | Bar feeder function ON (X28) |
| M81 | Bar feeder function OFF |
| M82 | Bar feeder feeding stop ON (Y20) |
| M83 | Bar feeder feeding stop OFF |
| M84 | Bar feeder backward allowed ON (Y1A) |
| M85 | Bar feeder backward allowed OFF |
| M400 | Wait for bar feeder bar change ON (X27) |
| M401 | Wait for bar feeder bar change OFF |

### Part counter and tool life

| M-code | Description |
|:-----|:-------------------------------------------------------------------|
| M465 | Part counter. Parameters: #8001 = M-code setting (465); #8002 = count start (0); #8003 = maximum count |
| M91 | Tool life ON (Pr. #1103 = 1) |
| M92 | Tool life OFF |

### Reserved M-codes for optional devices (high-pressure coolant)

| M-code | Description |
|:---------|:---------------------------------------------------------------|
| M86 | Reserved M-code 1 ON (Y2A / KA43) |
| M87 | Reserved M-code 1 OFF |
| M88 | Reserved M-code 2 ON (Y2B / KA44) |
| M89 | Reserved M-code 2 OFF |
| M90 | Reserved M-code 3 ON (Y2C / KA45) |
| M91 | Reserved M-code 3 OFF |
| M92 | Reserved M-code 4 ON (Y2D / KA46) |
| M93 | Reserved M-code 4 OFF |
