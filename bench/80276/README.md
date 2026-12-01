# 80276 final amplifier bench checks

**Proposed. No hardware results have been recorded.** The simulation comparisons
and empty measured fields are in the [board document](../../80276.md). Record the
radio serial number, supply voltage at the board, heat-sink temperature, test
frequency, drive level, and load for each run.

Use the heat sink with both bias diodes in thermal contact. Make connections with
power off, connect the RF load before keying, and start with the drive fully down.
Use a 50 Ω dummy load rated for the radio if it is installed in the set. For the
isolated board, keep drive at the low levels below and use current-limited supplies
whose returns share the chassis ground. Both RF connectors are phono jacks. Use
short coax and a suitable adapter on each. Measure RF voltage at the labeled
board port with a calibrated tee and a high-impedance probe, or use a calibrated
coupler. One 50 Ω termination belongs on the output path. A second parallel
50 Ω instrument input changes the load.

## 1. Keying and idle current

| Item | Connection or setting |
|:--|:--|
| Supply | 13.8 V at J76-4 `+12 DRIVER` and J76-7 `+12 FINAL`, measured at the feedthroughs |
| Current | Separate channels or low-burden shunts in the driver and final supply leads. Use an oscilloscope and differential shunt measurements to capture a transition. |
| Control voltages | Observe J76-3 `T`, J76-6 `BIAS`, and J76-5 `BIAS DIODE` against chassis |
| RF | Drive fully counterclockwise during the factory adjustments. Load at `OUT` for an isolated board or the antenna jack on an installed radio. |
| Controls | Use `SB-N` for the manual’s terminal-voltage comparison and `LOCK` for its idle-current adjustments. |

1. At stable heat-sink temperature, record receive and transmit voltages and
   currents with no RF drive. Trigger on `T` and capture both supply currents. If available, sample the loaded `OUT` through suitable attenuation with the source muted.
   Keep the cable connections and trigger reference fixed between captures.
2. For the factory driver procedure, isolate the small red jumper from the second
   small feedthrough to the large +12 V lug, insert an ammeter in series, and use
   `LOCK` with drive fully down. Adjust R76-11 through the shield access hole for
   **4–8 mA**. Observe the manual’s clockwise direction if bringing up the current.
   Restore the jumper with power off after measuring.
3. For the factory final procedure, insert the ammeter in the radio’s +12 V lead.
   With the dummy load attached, `LOCK` selected and drive fully down, find the
   direction that decreases current on 80281 R9. Advance from the resulting
   cutoff baseline to a **0.5 A increase**. Stop at the factory limit and record
   the bias voltage and both current readings. The manual’s 1.5–2 A estimate is
   for the entire radio at the resulting setting.
4. For an isolated-board comparison, sweep the bias source gradually from cutoff
   to the nominal final idle current, watching the ammeter throughout. Use the
   installed regulator for an installed-radio comparison. Keep the driver setting
   and supply voltage fixed.

Manual PDF pages 44 and 49 / printed pages 3-28 and 3-33 give the adjustments.

## 2. Push-pull RF signal path

| Item | Connection or setting |
|:--|:--|
| RF generator | 14.2 MHz through 50 Ω at J76-1 `IN`. Start at 10 mV peak open-circuit source amplitude, equivalent to 10 mV peak-to-peak into a matched termination. |
| Oscilloscope | Two channels at J76-1 `IN` and J76-2 `OUT`, each referred to its jack shell |
| Load | 50 Ω at J76-2 `OUT` |
| Bias | Transmit bias, with both no-drive currents recorded before applying RF |

1. Confirm both idle currents with the generator at zero. Set the generator to
   the test level. Measure the actual loaded RF voltage at `IN`.
2. Capture several cycles at both ports without changing the generator or probe
   settings. Save peak-to-peak voltages and phase if the instrument channels have
   been checked for timing skew.
3. Calculate the output-to-input RMS voltage ratio using the fundamental
   component if the instrument can isolate it. Leave the shield in place.

## 3. Broadband response

| Item | Connection or setting |
|:--|:--|
| Generator and scope or calibrated network receiver | 50 Ω source at J76-1 `IN`. Read loaded `IN` and J76-2 `OUT` voltages. |
| Bias and load | Same transmit state and 50 Ω load as the signal-path check |
| Sweep | 3.5–30.0 MHz. Begin at the signal-path study’s low level. |

1. Calibrate or check the two measurement paths with a through connection so
   their frequency dependence can be accounted for.
2. On the isolated amplifier with the factory feedback intact, record both port
   amplitudes over the sweep. Cover 3.5, 7, 14.2, 21, and 28 MHz at a minimum.
   Repeat at half drive. Keep the bias, load, and cable arrangement fixed.
3. Compare ratios between drives. If they differ materially, lower drive or
   improve the measurement floor before interpreting the sweep. Compare only the
   intact case on the radio. The altered feedback and magnetics cases are
   sensitivity comparisons in the simulator.

## 4. Bias and crossover distortion

| Item | Connection or setting |
|:--|:--|
| Generator | 14.2 MHz, 50 Ω source to J76-1 `IN`. Simulation uses 100 mV peak open-circuit, equivalent to 100 mV peak-to-peak into a matched termination. Start lower and verify the waveform and current. |
| Scope and spectrum analyzer | J76-2 `OUT` through a calibrated tee or coupler and attenuation suitable for the instrument. Capture the fundamental and harmonics through 142 MHz if the fixture and analyzer cover that range. |
| Load and controls | 50 Ω at `OUT`, heat sink installed, driver bias fixed, final bias adjustable with idle supply current monitored |
| Signal quality | Verify generator harmonics are below the levels you plan to measure and account for the frequency response of the samples and attenuator. |

1. With RF off, record the nominal final idle current and output-noise floor.
   Apply low RF drive and record loaded `IN`, `OUT`, and the spectrum.
2. Reduce final bias with RF off, then apply the same generator setting for a
   brief capture. Record both the new idle current and the loaded input voltage.
   Keep the source setting, load, and attenuation fixed across the comparisons.
3. Restore the nominal idle setting with RF off and confirm the original trace.
   Record a third-harmonic ratio if the higher harmonics lie above the
   measurement floor. To compare the simulation's total harmonic distortion,
   include harmonics 2–10 and record any that fall below that floor.

The modeled results use an isolated board. An antenna-port measurement
includes the 80307 low-pass filter and cannot establish raw amplifier harmonic
levels. See manual PDF page 46 / printed page 3-30.

## 5. Temperature tracking study gap

| Item | Connection or setting |
|:--|:--|
| Temperature | Thermocouple or contact probe on the heat sink near the mounted bias diodes |
| Voltage | High-impedance meter at J76-5 `BIAS DIODE` and J76-6 `BIAS` |
| Currents | Series or low-burden shunt readings at J76-4 `+12 DRIVER` and J76-7 `+12 FINAL` |
| Operating state | Dummy load installed, `LOCK`, RF drive fully down, both diode mounts and both bias adjustments left in place |

Record the cold readings after bias has settled, then record the same quantities
after the heat sink reaches a stable warmer temperature. Keep the bias settings
and supply arrangement fixed. Record the actual temperature change and time
between readings. The comparison will help constrain diode tracking and the
80281 response.

## 6. Rated power and transmit-chain harmonics study gap

| Item | Connection or setting |
|:--|:--|
| RF power meter and load | Antenna jack through a directional wattmeter to a 50 Ω dummy load rated for the transmitter |
| Spectrum sample | Rated directional sampler at the antenna jack and a suitably isolated, rated sampling connection at J76-2 `OUT` |
| Supply reading | Voltage and current at the transceiver input |
| Operating state | Correct band selected, heat sink installed, begin with low drive |

Calibrate the power meter and both sampling paths over the frequencies of
interest. Record the supply power and antenna output as drive rises. Keep the
load and band fixed while collecting a paired raw-output and antenna spectrum.
A raw-output sample belongs on a path that still terminates the amplifier
correctly. The measured difference between spectra will constrain output
network loss and filter attenuation.
