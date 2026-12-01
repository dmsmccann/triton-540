# 80307 output filter operation study

The [board write-up](../../../../80307.md) explains the complete signal
path and the [bench procedure](../../../../bench/80307/README.md) covers
both proposed measurements.

## Reproduce the study

From the repository root, with KiCad CLI and ngspice installed, run:

```powershell
uv run --with matplotlib python spice/tools/run_80307_operation.py
```

The runner looks for the executables on PATH and also supports the
project's usual KiCad 10 and ngspice 46 locations on Windows. It calls
KiCad to export the standalone filter sheet from the project root so the
relative model path resolves. The runner checks all 26 passive
connections and values and the two switch commons against the
[factory drawing, PDF p. 46 / printed p. 3-30](../../../../literature/540%20Triton%20Owner%20Manual.pdf#page=46).
Scratch decks and raw files go to `spice/generated/80307-operation/`.

## Fixture and normalization

- Source and load are both 50 Ω. The source voltage is 1 V AC before its
  series resistor. A direct connection delivers 0.5 V to the load.
- The recorded through response is `20 log10(|V(OUTPUT)| / 0.5 V)`.
  The input reflection magnitude is `|2 × V(INPUT) / 1 V − 1|`,
  using complex voltage. Its square is the fraction of incident power
  returned toward the source.
- Five ngspice AC sweeps set `S4_POS` to 1 through 5. The sixth keeps
  position 5 and opens C07-16 to show its contribution.
- Each sweep has 3,981 samples from 0.5 to 100 MHz inclusive, at 25 kHz
  spacing. Harmonic comparisons use grid values at each fundamental
  and its multiples. The −3 dB frequencies are the first sampled points
  at or below −3 dB relative to the through reference. Notch sample
  frequency has the same 25 kHz resolution.
- The switch has 20 mΩ closed contacts and 1 TΩ open contacts. Inductors
  and capacitors use their nominal factory values. The model omits
  their internal losses, stray capacitance and coupling, coil
  saturation, and the frequency-dependent loads from the installed
  amplifier and bridge.

## Retained evidence

- [Manifest](manifest.csv) lists the six actual simulator runs.
- [Full sweep data](data/ac-response.csv) retain sampled transmission
  and reflection for each run.
- [Band summary](data/band-summary.csv) records both tuning edges, lowest
  transmission within the span, first −3 dB sample, lowest paired
  harmonic rejection, and the highest reflected power in the span.

![Five switch positions on wide and expanded frequency scales](figures/band-response.png)

**Figure 07-1.** All five selected filters, with their nominal operating spans shaded

Figure 07-1 shows harmonic rejection in all five positions and a
pronounced roll-off across the nominal 10-meter tuning span. The modeled
10-meter filter reflects about 69% of the incoming power at 30 MHz.

![10-meter transmission with C07-16 fitted and open](figures/10m-c16.png)

**Figure 07-2.** C07-16 makes the notch near 43 MHz and changes the 10-meter passband

Figure 07-2 compares fitted and open C07-16. At the 43.025 MHz grid
sample, the model changes from about −11 dB transmission with the
capacitor open to about −86 dB with it fitted. The predicted dip
depth is sensitive to component and layout losses. At 30 MHz the
fitted circuit delivers 56% of the voltage from a straight-through
connection, against 97% with the capacitor open. The open case
isolates the capacitor's effect for diagnosis.
