# Schematics and transient measurements

[Project overview](../README.md) · [Sizing calculation](design.md) · [Raw measurements](../data/measurements.csv)

These seven original figures come from the EE 5323 project report. Select an image to inspect the device labels or cursor readouts at full resolution.

## Signal path

![Virtuoso top-level path with nodes A, B, C, and D](figures/path.png)

The three cells form the timed path from A to D. The final inverter load belongs in the simulation testbench and is absent from this cell view.

## Transistor implementation

| [Inverter](figures/inverter.png) | [NAND3](figures/nand3.png) | [NOR2](figures/nor2.png) |
|:---:|:---:|:---:|
| ![Inverter, 8 fins per device](figures/inverter.png) | ![NAND3, three parallel p-channel and three series n-channel devices](figures/nand3.png) | ![NOR2, two series p-channel and two parallel n-channel devices](figures/nor2.png) |
| A → B | B → C | C → D |

## Reading the waveforms

Use the difference between the cursors, labeled **DeltaX**, because the absolute timestamps are displayed with fewer significant digits. The trace colors change between runs. Both measurements start at the rising input and end at the falling output near half the 0.8 V supply.

### Case A · 24.022 ps

The cyan trace is A and the magenta trace is D.

![Case A CosmosScope measurement showing DeltaX of 24.022 ps](figures/case-a.png)

### Case B · 24.306 ps

The magenta trace is A and the green trace is D.

![Case B CosmosScope measurement showing DeltaX of 24.306 ps](figures/case-b.png)

## Original sizing worksheet

The drawing labels the first and last n-channel widths as 8 and 120 fins. The [calculation notes](design.md) explain why this matters when comparing the worksheet to the project introduction.

![Handwritten path effort, transistor stacks, sizing factors, and fin targets](figures/worksheet.png)
