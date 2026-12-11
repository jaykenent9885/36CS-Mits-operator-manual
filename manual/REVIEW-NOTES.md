# Review notes: items to confirm before release

The edited manual keeps every value, setting, part number, and code from the original
(`docs/source/genturn-36cs-mitsubishi-operator-manual-eng.pdf`, Edition 1.0, May 2024).
While editing, the items below looked wrong, unclear, or contradictory. They have **not**
been changed in the manual unless stated. Please confirm each one with engineering and
then edit `manual/source/*.md` (or ask Claude to) and rebuild.

Page numbers refer to the printed page numbers in the original PDF.

## Resolved (confirmed by Ken, 2026-12-11)

| # | Item | Decision | Change made |
|:-:|:--|:--|:--|
| 1 | Air pressure | 0.6 MPa is correct | Specifications now read 0.6 MPa (matches "above 80 psi" in 3.6). |
| 2 | Coolant tank capacity | 280 L is correct | Specifications changed from 240 L to 280 L. |
| 3–4 | Power cable / ground wire sizes | Not to be published | Wire sizes removed from 3.4.4 (now "Grounding"), from 5.3.1 (the 38 mm² step), and the "14mm²" labels were removed from the power connection diagram in 4.3. |
| 8 | M10 / M11 | M10 closes the chuck, M11 opens it | 6.5 and the M-code list updated. M210/M211 in 6.5 were changed to the same pattern (M210 close, M211 open), because the $2 program example uses M211 before moving onto the part and M210 after. **Please confirm M210/M211.** |

## A. Values that conflict or look wrong (still open)

| # | Section | Issue | What the edited manual says now |
|:-:|:--|:--|:--|
| 5 | 3.4.4 Grounding (p. 27) | Original: "The Grounding resistance should less than 100 OHMS if not possible ground the machine." The second half is unclear. | Shortened to "The grounding resistance must be less than 100 Ω." Please confirm the intended meaning. |
| 6 | 3.3 Installation conditions (p. 26) | Humidity reads "Less than 30–95% (non-condensing)", which is unclear; section 1.2 and 3.3 item 2 say "less than 95%". | Written as "30–95% (non-condensing)". |
| 7 | 3.3 (p. 26) | "Electromagnetic compatibility: Less than IEC 810 Level 3." IEC 810 does not look like the right standard (possibly IEC 801 / IEC 61000-4). | Unchanged. |
| 9 | 10.2 M-codes (p. 67–68) | **M70** is listed twice (cancel chuck-unclamp speed limit, and part ejector backward). **M91/M92** are listed both as tool life ON/OFF and as reserved M-codes 3 OFF / 4 ON. Alarms A6 and A35 refer to "M92" for tool life. | Unchanged; all entries kept. |
| 10 | 10.1 G-codes (p. 62–63) | **G36** appears twice (circular thread cutting CCW, and "G36/G37" automatic tool length measurement). | Unchanged. |
| 11 | 10.1 G-codes (p. 64–65) | **G98** was described as "Synchronous feed (feed per minute)". Feed per minute is asynchronous feed. | **Corrected** to "Asynchronous feed (feed per minute)". |
| 12 | 13. Bar feeder (p. 85) | The program uses **M86/M87** to wait for the bar change, but the M-code list says the bar-change wait codes are **M400/M401**, and M86/M87 are reserved high-pressure-device codes. | Program unchanged. |

## B. Content that is unclear or may be incomplete

| # | Section | Issue |
|:-:|:--|:--|
| 13 | 1.5.1 Hazard diagram (p. 7) | The callout numbers in the original drawing were broken Word field codes ("eq \o\ac(○,1)"). **Fixed:** replaced with clean circled numbers. Two labels in the original were cut off at the page edge (only "eq" was visible), so hazards 6, 7, and 13 have no number on the drawing. The lower-right ③ has no arrow, as in the original. A fresh export from the source drawing would be best. |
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
