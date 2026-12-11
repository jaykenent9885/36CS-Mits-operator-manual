# Review notes: items to confirm before release

The edited manual keeps every value, setting, part number, and code from the original
(`docs/source/genturn-36cs-mitsubishi-operator-manual-eng.pdf`, Edition 1.0, May 2024).
While editing, the items below looked wrong, unclear, or contradictory. They have **not**
been changed in the manual unless stated. Please confirm each one with engineering and
then edit `manual/source/*.md` (or ask Claude to) and rebuild.

Page numbers refer to the printed page numbers in the original PDF.

## A. Values that conflict or look wrong (highest priority)

| # | Section | Issue | What the edited manual says now |
|:-:|:--|:--|:--|
| 1 | 2.2.1 Specifications (p. 15) vs. 3.6 Air unit (p. 30) | Air pressure is listed as **0.6 bar** (≈ 8.7 psi), but 3.6 requires **above 80 psi** (≈ 5.5 bar). 0.6 bar is almost certainly meant to be **0.6 MPa** (6 bar ≈ 87 psi). | Unchanged: "0.6 bar" and "above 80.0 psi". |
| 2 | 2.2.1 (p. 15) vs. 3.5 Oil requirement (p. 29) | Coolant tank capacity is **240 L** in the specifications but **280 L** in the oil table. | Unchanged in both places. |
| 3 | 3.4.4 Wire size (p. 27) | The inch conversions are wrong: 14 mm² is about 0.022 in², not "0.55 inch²"; the ground wire "0.055 inch²" is also wrong. | Inch values **removed**; only the 14 mm² values are kept. |
| 4 | 3.4.4 (p. 27) vs. 5.3.1 step 2 (p. 40) | Main power wire is **14 mm²** in 3.4.4 but **38 mm²** in 5.3.1. | Unchanged in both places. |
| 5 | 3.4.4 Grounding (p. 27) | Original: "The Grounding resistance should less than 100 OHMS if not possible ground the machine." The second half is unclear. | Shortened to "The grounding resistance must be less than 100 Ω." Please confirm the intended meaning. |
| 6 | 3.3 Installation conditions (p. 26) | Humidity reads "Less than 30–95% (non-condensing)", which is unclear; section 1.2 and 3.3 item 2 say "less than 95%". | Written as "30–95% (non-condensing)". |
| 7 | 3.3 (p. 26) | "Electromagnetic compatibility: Less than IEC 810 Level 3." IEC 810 does not look like the right standard (possibly IEC 801 / IEC 61000-4). | Unchanged. |
| 8 | 6.5 Loading (p. 56) vs. 10.2 M-codes (p. 67) | 6.5 says **M10 = chuck open, M11 = chuck close**, and **M210/M211** for the right chuck. The M-code list says **M10 = clamp, M11 = unclamp** (for both $1 and $2) and has no M210/M211. | Unchanged in both places. |
| 9 | 10.2 M-codes (p. 67–68) | **M70** is listed twice (cancel chuck-unclamp speed limit, and part ejector backward). **M91/M92** are listed both as tool life ON/OFF and as reserved M-codes 3 OFF / 4 ON. Alarms A6 and A35 refer to "M92" for tool life. | Unchanged; all entries kept. |
| 10 | 10.1 G-codes (p. 62–63) | **G36** appears twice (circular thread cutting CCW, and "G36/G37" automatic tool length measurement). | Unchanged. |
| 11 | 10.1 G-codes (p. 64–65) | **G98** was described as "Synchronous feed (feed per minute)". Feed per minute is asynchronous feed. | **Corrected** to "Asynchronous feed (feed per minute)". |
| 12 | 13. Bar feeder (p. 85) | The program uses **M86/M87** to wait for the bar change, but the M-code list says the bar-change wait codes are **M400/M401**, and M86/M87 are reserved high-pressure-device codes. | Program unchanged. |

## B. Content that is unclear or may be incomplete

| # | Section | Issue |
|:-:|:--|:--|
| 13 | 1.5.1 Hazard diagram (p. 7) | The callout numbers in the drawing are broken Word field codes ("eq \o\ac(○,1)" instead of ①). The drawing should be re-exported from the source file. |
| 14 | 8. Hydraulic system (p. 59) | The hydraulic diagram runs off the page in the original, so only part of it is visible. A complete drawing is needed. |
| 15 | 6.1.2 Warm-up (p. 42) | "Minimum 10 minutes" total, but four speed steps at "10 min each" adds up to 40 minutes. Which is correct? |
| 16 | 6.2.2 Mode dial (p. 47–48) | The MEM position is described as "Execute program of one system only" and AUTO as "Execute part program stored in memory". The pairing looks reversed or unclear; EDIT is described as "only works in Fanuc", which is odd for a Mitsubishi manual. |
| 17 | 6.2.4 heading (p. 52) | The original heading "Override & Feed Rate Selection" did not match the content (collet, work light, part catcher, etc.). **Renamed** to "Auxiliary Function Buttons". The override dials are covered in 6.2.2. |
| 18 | 7.2.3 (p. 57) | Heading says "Half-yearly maintenance" but the list is titled "Monthly and non-periodical inspection list". Which interval is correct? |
| 19 | 9. Troubleshooting (p. 61) | Rows 18 and 19 were merged in the original. Only alarm A18 is shown; please confirm whether A19 exists. Alarm A7 (Barfeeder Not Ready) and A13/A14 have no "Operate" text. A23 and A24 both list overload relay X16. |
| 20 | Model names | The cover says GEN TURN 36CS, but the body uses CB-36(32)M and CB-32/36MB. Confirm these model codes are intended. |
| 21 | 12.2 Program example (p. 82) | `S0M3(--` has an unclosed comment, and $2 uses N3 twice. Several M-codes used in the example (M43, M443, M243, M45, M445, M245, M50/M51, M250/M251, M76/M77, M100/M101, M210/M211) are not in the M-code list. |

## C. Editorial changes made (no technical change)

- Rewrote all prose for grammar, spelling, and professional tone; used consistent imperative
  voice for instructions and consistent units (kW, kVA, mm², °C, Ω).
- Regenerated the table of contents (the original index had wrong page numbers and was
  missing 1.8 Disposal). Added section numbers 10.1/10.2, 11.1/11.2, and 12.1/12.2.
- Rebuilt all tables (specifications, oil, safety devices, alarms, G/M-codes, PLC and L
  switches) as real tables. On-screen text (alarm messages, PLC switch names) is kept
  exactly as it appears on the control, including its spelling (for example
  `BAR FEEDRER ALARM`, `PARTS CATHER`, `AUPO VALID`).
- Program listings are reproduced line-for-line. Two comment lines that wrapped in the
  original PDF were rejoined, and the explanatory comments in the G114.1 example were moved
  into notes under the listing.
- Added standard DANGER / WARNING / CAUTION / NOTE callouts around existing safety text.
