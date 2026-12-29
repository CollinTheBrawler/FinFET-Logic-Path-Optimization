# From logical effort to fin counts

[Project overview](../README.md) · [Original worksheet](figures/worksheet.png) · [Circuit evidence](evidence.md)

Larger transistors can drive the next gate more quickly, but they also make the preceding gate work harder. The sizing problem is to balance that tradeoff over the three stages while keeping the first inverter fixed.

## 1. Normalize the gates

The project assumes equal p-channel and n-channel drive per fin. A reference inverter uses eight fins on each device. In the three-input NAND, three n-channel devices conduct in series, so each gets three times the reference width. In the two-input NOR, the pair of series p-channel devices each get twice the reference width.

| Gate | Relative p / n widths | Logical effort per input $g$ | Parasitic delay $p$ |
|---|---:|---:|---:|
| Inverter | 1 / 1 | 1 | 1 |
| NAND3 | 1 / 3 | 2 | 3 |
| NOR2 | 2 / 1 | 1.5 | 2 |

For each gate, divide the sum of the two widths driven by one input by the inverter's sum of two. This gives a path logical effort of $G = 1 × 2 × 1.5 = 3$. The parasitic terms sum to $P = 6$.

## 2. Balance the stages

Let $L$ be the load capacitance divided by the first inverter's input capacitance. With no branches, the path effort is $3L$. Under the continuous sizing model, minimum delay occurs when the three stage efforts are equal.

$$
s = (3L)^{1/3}, \qquad D_{min} = (6 + 3s)\tau
$$

Here $s$ is the common stage effort and $\tau$ is the technology delay unit. The project provides no calibration that converts this model to picoseconds.

Working forward in units of inverter input capacitance gives $C_{NAND} = s$ and $C_{NOR} = s^2/2$. Dividing by each gate's logical effort gives its drive scale, $a = s/2$ and $b = s^2/3$. For $u$ fins per inverter device, the NAND3 uses $(ua, 3ua)$ and the NOR2 uses $(2ub, ub)$ in p/n order.

## 3. Check the load assumption

| Source or calculation | Load ratio | Stage effort | Delay in $\tau$ | NAND3 p / n | NOR2 p / n |
|---|---:|---:|---:|---:|---:|
| Handwritten calculation | 15× | 3.56 | 16.68 | 14.24 / 42.72 | 67.52 / 33.76 |
| Calculator, full precision internally | 15× | 3.5569 | 16.671 | 14.23 / 42.68 | 67.47 / 33.74 |
| Calculator, introduction's load | 25× | 4.2172 | 18.651 | 16.87 / 50.61 | 94.85 / 47.43 |

The worksheet rounds the stage effort and the scale factors before calculating widths. This explains the small differences in the first two rows. Changing the assumed load has a much larger effect. For example, the NOR2 p-channel target increases from about 67 to 95 fins.

## 4. Interpret the integer implementations

The [NAND3 schematic](figures/nand3.png) shows 11 fins across each of four fingers per n-channel device, giving 44 effective fins. The [NOR2 schematic](figures/nor2.png) uses 17 fins on four p-channel fingers and two n-channel fingers, giving 68 and 34. This matches case A.

Taking the mathematical ceiling of 42.72 gives 43, while the schematic uses 44. Likewise, the floor of 33.76 is 33, while case B uses 32. The two cases therefore compare specific implementations. To isolate the effect of one width, vary it alone with the load, input slew, temperature, and other widths held fixed. Measure both output transitions before choosing a design for a worst-case timing target.

## Terminology

| Symbol or term | Meaning |
|---|---|
| INV, NAND3, NOR2 | Inverter, three-input negated AND, two-input negated OR |
| FinFET | Fin field-effect transistor |
| VDD, VSS | Positive supply and ground reference |
| $t_{pHL}$ | Propagation delay for a high-to-low output transition |
| SPICE | Simulation Program with Integrated Circuit Emphasis, the simulator family that includes HSPICE |
