# 80307 bench checks

*Proposed. These measurements have not been made.* The [board write-up](../../80307.md)
explains the expected response and holds the measured-versus-simulated tables.

## 1. Five-band response

| Item | Setup |
|---|---|
| Assembly state | Radio off and DC supply disconnected. Isolate 80307 INPUT from 80276 and OUTPUT from 80284. Keep both chassis returns and the original lead dress where practical. |
| Source | Vector network analyzer (VNA) port 1, 50 Ω, about −10 dBm, at 80307 INPUT / S07-1A common. |
| Receiver and load | VNA port 2, 50 Ω, at 80307 OUTPUT / S07-1B common. Bond cable shields to 80307 chassis return at each end. |
| Controls | BAND selects 3.5, 7, 14, 21, or 28 MHz. The isolated filter has no operating mode or gain-control setting. |
| Sweep | 0.5–100 MHz, 25 kHz spacing for direct model comparison, with averaging or reduced receiver bandwidth if needed. |
| Safety | Leave radio power disconnected and verify isolation before connecting the analyzer. Keep the analyzer disconnected from any powered transmitter output. |

1. Before connecting the analyzer, measure the settled DC resistance from
   INPUT to OUTPUT for each BAND setting. Check both RF connections for
   an unintended chassis short. Record any intermittent changes when a
   band is reselected.
2. Calibrate both reflection and through measurements at the test cable
   ends. Verify the cables with a through connection and check the
   stopband measurement floor with the ports separately terminated.
3. Connect the isolated board. Record `S21`, transmission to OUTPUT,
   and `S11`, reflection at INPUT, in all five BAND positions. Save
   each trace with the band position, drive, and calibration details.
4. Calculate the wanted response minus the response at twice and three
   times the frequency, pairing each fundamental with its own harmonics.
   Compare with the first [results table](../../80307.md#five-band-transmission-and-harmonic-rejection).
   For reflection, convert the magnitude of S11 to reflected power as
   `100 × |S11|²` percent. Keep cables, bonding, and calibration fixed
   while switching bands.

A large reflected fraction at the high end of 10 meters would support
the modeled 50 Ω mismatch. Significant transmission loss without a
corresponding reflection would point toward loss or coupling to other
paths in the physical assembly.

## 2. 10-meter notch

| Item | Setup |
|---|---|
| Source and receiver | Same calibrated 50 Ω VNA setup at 80307 INPUT and OUTPUT, about −10 dBm. |
| Controls and safety | Select BAND 28 MHz. Keep the radio unpowered and the PA and SWR/ALC leads isolated throughout. |
| Sweep | Review the 22–95 MHz portion of the wide run. Repeat over 40–46 MHz with 5 kHz or finer spacing and the same reference planes. |

1. Measure the fitted board first. Record transmission and reflection at
   28 and 30 MHz, the frequency and depth of the notch, and the analyzer
   floor. If the notch reaches the floor, record a bound on attenuation.
2. Re-select 28 MHz and repeat the sweep with the cables and ground
   connections in place. This checks whether switch contact repeatability
   affects the reading.
3. An open-C07-16 comparison may be made on a separate reproduction.
   Keep its leads and fixture fixed between the fitted and open sweeps.
   The original board can stay intact. Enter the measurements in the
   [notch results table](../../80307.md#what-c07-16-changes-on-10-meters).

The notch frequency constrains the effective inductance and capacitance
of L07-9 and C07-16. Its depth helps show the influence of losses and
stray coupling once the analyzer floor is known.
