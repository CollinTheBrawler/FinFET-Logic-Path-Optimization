# Delay optimization of a 16 nm FinFET logic path

How much delay can a few extra fins save? Across two HSPICE simulations, the faster design drove the output low in **24.022 ps**, a **1.17%** reduction from 24.306 ps. The design uses logical effort to choose starting sizes, then compares two realizable sets of integer fin counts.

![A rising input propagates through an inverter, NAND3, and NOR2 to a falling output D. The load inverter sits beyond D.](docs/figures/logic-path.svg)

[Design calculations](docs/design.md) · [Virtuoso schematics and waveforms](docs/evidence.md) · [Measurement data](data/measurements.csv) · [Python calculator](sizing.py)

## What changed

The input inverter stayed at eight fins per device. Case A added one fin to each p-channel device and two to each n-channel device in the NAND3. It also added two fins to each n-channel device in the NOR2.

| HSPICE run | NAND3 p / n | NOR2 p / n | A rising → D falling |
|:---|---:|---:|---:|
| [Case A](docs/figures/case-a.png) | 15 / 44 | 68 / 34 | **24.022 ps** |
| [Case B](docs/figures/case-b.png) | 14 / 42 | 68 / 32 | 24.306 ps |

Each pair gives the effective fin count **per transistor**. Several devices changed together, so the **0.284 ps** difference measures their combined effect. Two runs establish which of these designs was faster, while a wider sweep would be needed to establish an optimum.

## How the delay was measured

The circuit was built in Cadence Virtuoso and simulated in Synopsys HSPICE using a TSMC 16 nm fin field-effect transistor (FinFET) process at **0.8 V and 110 °C**. The input used 20 ps linear rise and fall times over the full supply range.

With the NAND3 side inputs high and the NOR2 side input low, each stage inverts its input. The CosmosScope cursors measure the interval from A rising through 0.4 V to D falling through 0.4 V. The load inverter contributes capacitance at D. Its own propagation delay falls outside this interval.

| Case A · 24.022 ps | Case B · 24.306 ps |
|:---:|:---:|
| [![Case A, cyan input and magenta output](docs/figures/case-a.png)](docs/figures/case-a.png) | [![Case B, magenta input and green output](docs/figures/case-b.png)](docs/figures/case-b.png) |

## Recalculate the gate sizes

Run from the repository root with Python 3.9 or newer. Only the standard library is required.

```bash
python3 sizing.py
python3 sizing.py --load 15 25 --unit-fins 8
python3 -m unittest discover -s tests -v
```

> **Load assumption**  
> The [worksheet](docs/figures/worksheet.png) shows a 120-fin load device and an 8-fin input device, a 15× ratio. The project introduction specifies 25×. The calculator covers both cases. The screenshots do not identify which load was present in the simulation deck.

The calculator estimates continuous fin counts and delay in normalized time units. It also reads the two archived measurements and computes the percentage change. Repeating the transistor simulations would require the original netlist, testbench, and licensed process models, which are outside this repository.

*University of Minnesota · EE 5323 · Project 2*
