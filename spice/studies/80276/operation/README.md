# 80276 final amplifier operation study

The [board document](../../../../80276.md) explains the circuit and interprets
each result. The [bench procedures](../../../../bench/80276/README.md) are
proposed hardware checks. This directory contains circuit-model evidence.

## Regenerate

From the repository root, run the following with Python, NumPy, Matplotlib,
KiCad CLI, and ngspice installed. The runner accepts the `KICAD_CLI` and
`NGSPICE_EXE` environment variables.

```powershell
python spice/tools/run_80276_operation.py
```

The runner exports the live 80276 sheet, checks 38 circuit elements and three
model includes, and maps the board ports to readable SPICE node names. It
retains CSVs, figures, and the run manifest here. Exported decks, full solver
samples, and logs go under `spice/generated/80276-operation/`.

## Fixture and cases

| Study | Source, bias, and perturbations | Evidence |
|:--|:--|:--|
| Keying and idle adjustment | 13.8 V on both collector feeds. No RF drive. Ideal sources step T from 0.2 V to 10.4 V, BIAS from 0 to 0.70 V, and BIAS DIODE from 0 to 0.60 V at the same time. Rise and fall each take 10 µs. Compare trapezoidal and Gear numerical integration at 5 ns maximum step and repeat the full keying cycle at 1 ns. Separately sweep R76-11 position and BIAS voltage at fixed transmit conditions. | [Gear keying](data/keying-gear.csv), [trapezoidal keying](data/keying-trap.csv), [R76-11 sweep](data/driver-trim.csv), [final bias sweep](data/final-bias.csv) |
| Push-pull signal path | 14.2 MHz, 10 mV peak open-circuit drive, 50 Ω source and load, nominal transmit bias. Retained waveforms cover the last ten cycles at 256 samples per cycle. | [Signal path](data/signal-path.csv) |
| Broadband feedback | AC around nominal transmit idle. 3.5–30 MHz at 100 kHz increments, 50 Ω source and load. A 100 mH series coil suppresses RF in each affected feedback branch while maintaining DC continuity. Magnetics cases scale all three signal-secondary ratios to 75% or 125% of nominal and simultaneously set coupling to 0.970 or 0.995. | [Broadband data](data/broadband.csv) |
| Final bias and crossover | 14.2 MHz, 100 mV peak open-circuit drive, 50 Ω source and load. BIAS at 0.60, 0.64 and 0.70 V. Two ideal 0 V voltage sources sense final collector branch currents. The harmonic analysis uses ten whole cycles at 256 points per cycle, with a 1.42 MHz bin spacing. Harmonic values are expressed in dBc relative to the fundamental. | [Harmonics](data/distortion-harmonics.csv), [Waveforms](data/distortion-waveforms.csv) |

Keying CSVs use a 0.5 µs retained grid. Peak checks use the solver samples.
Signal-path and distortion CSVs use a 0.275 ns retained grid. Phase
measurements compare each pair at the fundamental. Plots remove the
collector DC average where labeled. The distortion residual subtracts the
DC average and fitted fundamental at OUT, and is shown as a percentage of the carrier peak. Values called RMS harmonic ratios
are equivalent to peak ratios for these sinusoidal components.

The 50 Ω source and isolated output termination are fixture assumptions.
The keyed sources impose voltages directly at the board pins. The fixture
omits the 80281 regulator, supply and lead impedance, and the 80307 output
filter. See the [80276 model notes](../../../models/README.md#80276-final-amplifier)
for winding and transistor assumptions.

## Retained figures

| Figure | Evidence |
|:--|:--|
| Figure 76-1 | [Keying and bias adjustments](figures/bias-and-keying.png) |
| Figure 76-2 | [Push-pull RF signal path](figures/push-pull-signal-path.png) |
| Figure 76-3 | [Broadband feedback and sensitivity](figures/broadband-feedback.png) |
| Figure 76-4 | [Final bias and waveform distortion](figures/bias-and-distortion.png) |

[Run manifest](manifest.csv) lists each case. [Summary metrics](data/summary.csv)
give the file-backed values used in the board document.
