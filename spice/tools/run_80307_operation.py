#!/usr/bin/env python3
"""Export and exercise the 80307 output filter in a 50-ohm fixture."""

from __future__ import annotations

import csv
import math
from pathlib import Path
import re
import shutil
import subprocess

import matplotlib.pyplot as plt

from ngspice_raw import db_ratio, parse_ascii_raw


ROOT = Path(__file__).resolve().parents[2]
SCHEMATIC = ROOT / "80307_low_pass_filter.kicad_sch"
MODEL = ROOT / "spice/models/80307_low_pass_filter_switch.lib"
GENERATED = ROOT / "spice/generated/80307-operation"
STUDY = ROOT / "spice/studies/80307/operation"
GRID_HZ = 25_000
FREQUENCIES = range(500_000, 100_000_001, GRID_HZ)

# Manual PDF p. 46 / printed p. 3-30. L in µH, C in pF, left to right.
# The frequency spans are nominal VFO coverage from PDF p. 26 / printed p. 3-10.
BANDS = (
    ("80m", 3.5, 4.0, 3.0, (390, 820, 220)),
    ("40m", 7.0, 7.5, 2.5, (120, 390, 390)),
    ("20m", 14.0, 14.5, 1.25, (68, 200, 150)),
    ("15m", 21.0, 21.5, 0.77, (68, 150, 68)),
    ("10m", 28.0, 30.0, 0.57, (24, 100, 24)),
)


def find_executable(names, locations):
    for name in names:
        found = shutil.which(name)
        if found:
            return Path(found)
    for location in locations:
        if location.is_file():
            return location
    raise FileNotFoundError(f"Install {names[0]} or add it to PATH.")


def checked_run(command, cwd):
    result = subprocess.run(command, cwd=cwd, capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError(f"{command[0]} failed:\n{result.stdout}{result.stderr}")


def verify_export(lines):
    """Check the switch pin order and every passive branch against the drawing."""
    parts = {line.split()[0]: line.split()[1:] for line in lines}
    switch = parts["XS07-1"]
    if switch[5] != "/INPUT-07" or switch[11:] != ["/OUTPUT-07", "SW_ROTARY_2X5", "POS={S4_POS}"]:
        raise ValueError(f"Unexpected S07-1 model or wiper connections: {switch}")
    if len(set(switch[:12])) != 12:
        raise ValueError("S07-1 has shorted throws or wipers.")

    def check(reference, first, second, value, suffix):
        a, b, actual = parts[reference]
        if {a, b} != {first, second} or not actual.endswith(suffix):
            raise ValueError(f"Unexpected connection or unit for {reference}: {parts[reference]}")
        if float(actual[:-1]) != value:
            raise ValueError(f"Unexpected value for {reference}: {actual}")

    center_nodes = []
    for index, (_, _, _, inductance, capacitances) in enumerate(BANDS):
        left, right = switch[index], switch[index + 6]
        first_l = f"L07-{2 * index + 1}"
        middle, = set(parts[first_l][:2]) - {left}
        if middle in switch[:12] or middle == "GND" or middle in center_nodes:
            raise ValueError(f"Invalid center node for {first_l}: {middle}")
        center_nodes.append(middle)
        check(first_l, left, middle, inductance, "u")
        check(f"L07-{2 * index + 2}", middle, right, inductance, "u")
        for offset, (node, value) in enumerate(zip((left, middle, right), capacitances), 1):
            check(f"C07-{3 * index + offset}", node, "GND", value, "p")
    check("C07-16", switch[4], center_nodes[4], 24, "p")
    if len(parts) != len(lines) or len(parts) != 27:
        raise ValueError("Expected one switch, ten inductors and sixteen capacitors.")


def export_circuit(kicad):
    exported = GENERATED / "80307-export.cir"
    checked_run([str(kicad), "sch", "export", "netlist", "--format", "spice",
                 "-o", str(exported), str(SCHEMATIC)], ROOT)
    deck = exported.read_text(encoding="utf-8")
    if not any(MODEL.name in line for line in deck.splitlines() if line.startswith(".include ")):
        raise ValueError("The KiCad export does not include the 80307 switch model.")
    lines = [line for line in deck.splitlines() if line and not line.startswith((".", "*"))]
    verify_export(lines)
    return [re.sub(r"(?<=\s)(GND|/INPUT-07|/OUTPUT-07)(?=\s)",
                   lambda match: {"GND": "0", "/INPUT-07": "dut_in", "/OUTPUT-07": "dut_out"}[match[0]],
                   line)
            for line in lines]


def sweep(ngspice, circuit, case, position, installed):
    netlist = GENERATED / f"{case}.cir"
    raw = GENERATED / f"{case}.raw"
    raw.unlink(missing_ok=True)
    components = [line for line in circuit if installed or not line.startswith("C07-16 ")]
    netlist.write_text("\n".join([
        f"Ten-Tec 80307 {case}",
        f'.include "{MODEL.as_posix()}"',
        f".param S4_POS={position}",
        *components,
        "Vdrive source 0 AC 1",
        "Rsource source dut_in 50",
        "Rload dut_out 0 50",
        ".control",
        "set filetype=ascii",
        f"ac lin {len(FREQUENCIES)} {FREQUENCIES[0]} {FREQUENCIES[-1]}",
        f"write {raw.name} v(dut_in) v(dut_out)",
        "quit",
        ".endc",
        ".end",
        "",
    ]), encoding="utf-8")
    checked_run([str(ngspice), "-b", netlist.name], GENERATED)
    names, values = parse_ascii_raw(raw)
    frequency, vin, vout = map(names.index, ("frequency", "v(dut_in)", "v(dut_out)"))
    if len(values) != len(FREQUENCIES) or any(
        not math.isclose(row[frequency].real, expected, rel_tol=0, abs_tol=0.01)
        for row, expected in zip(values, FREQUENCIES)
    ):
        raise ValueError(f"Unexpected sweep grid in {case}.")
    return {
        expected: (db_ratio(row[vout], 0.5), abs(2 * row[vin] - 1))
        for expected, row in zip(FREQUENCIES, values)
    }


def write_csv(path, header, rows):
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def summarize(response, low_mhz, high_mhz):
    low, high = round(low_mhz * 1e6), round(high_mhz * 1e6)
    band = range(low, high + 1, GRID_HZ)
    def gain(hz):
        return response[hz][0]

    worst = min(gain(hz) for hz in band)
    second = min(gain(hz) - gain(2 * hz) for hz in band)
    third = min(gain(hz) - gain(3 * hz) for hz in band)
    first_below = next(hz for hz in FREQUENCIES if gain(hz) <= -3)
    reflected = max(response[hz][1] for hz in band)
    return (gain(low), gain(high), worst, first_below / 1e6,
            second, third, 100 * reflected ** 2)


def plot(responses):
    plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})
    fig, (wide, detail) = plt.subplots(2, 1, figsize=(9, 8), layout="constrained")
    mhz = [frequency / 1e6 for frequency in FREQUENCIES]
    for name, low, high, *_ in BANDS:
        through = [point[0] for point in responses[name].values()]
        line, = wide.plot(mhz, through, label=name, linewidth=1.8)
        detail.plot(mhz, through, color=line.get_color(), linewidth=1.8)
        detail.axvspan(low, high, color=line.get_color(), alpha=0.14)
    wide.set(xlim=(0, 100), ylim=(-85, 2), title="All five BAND selections")
    wide.legend(ncols=5, loc="upper right")
    detail.axhline(-3, color="0.4", linewidth=0.9, linestyle=":", label="−3 dB")
    detail.set(xlim=(2.5, 31), ylim=(-6, 0.25), title="Operating spans shaded")
    detail.legend(loc="lower left")
    for ax in (wide, detail):
        ax.set(xlabel="Frequency (MHz)", ylabel="Transmission (dB)")
        ax.grid(alpha=0.25)
    fig.savefig(STUDY / "figures/band-response.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 4.4), layout="constrained")
    for name, label in (("10m", "Factory C07-16 fitted"), ("10m-no-c16", "C07-16 open")):
        ax.plot(mhz, [v[0] for v in responses[name].values()], label=label, linewidth=2)
    ax.axvspan(28, 30, color="#4477aa", alpha=0.12, label="10 m operating span")
    ax.axvline(1 / (2 * math.pi * math.sqrt(0.57e-6 * 24e-12)) / 1e6,
               color="0.35", linestyle=":", label="Calculated LC notch")
    ax.set(xlim=(22, 95), ylim=(-95, 2), xlabel="Frequency (MHz)", ylabel="Transmission (dB)")
    ax.grid(alpha=0.25)
    ax.legend()
    fig.savefig(STUDY / "figures/10m-c16.png", dpi=150)
    plt.close(fig)


def main():
    for directory in (GENERATED, STUDY / "data", STUDY / "figures"):
        directory.mkdir(parents=True, exist_ok=True)
    kicad = find_executable(("kicad-cli",), (
        Path(r"C:\Program Files\KiCad\10.0\bin\kicad-cli.exe"),
    ))
    ngspice = find_executable(("ngspice_con", "ngspice"), (
        ROOT / "spice/runtime/ngspice-46/bin/ngspice_con.exe",
        Path(r"C:\Tools\ngspice-46\Spice64\bin\ngspice_con.exe"),
    ))
    circuit = export_circuit(kicad)
    cases = [(band[0], position, True) for position, band in enumerate(BANDS, 1)]
    cases.append(("10m-no-c16", 5, False))
    responses = {case: sweep(ngspice, circuit, case, position, installed)
                 for case, position, installed in cases}

    write_csv(STUDY / "data/ac-response.csv",
              ("case", "frequency_hz", "transmission_db", "input_reflection_magnitude"),
              ((case, hz, f"{db:.6f}", f"{reflection:.8f}") for case, points in responses.items()
               for hz, (db, reflection) in points.items()))
    spans = {name: (low, high) for name, low, high, *_ in BANDS}
    spans["10m-no-c16"] = spans["10m"]
    write_csv(STUDY / "data/band-summary.csv",
              ("case", "band_low_mhz", "band_high_mhz", "low_edge_db", "high_edge_db",
               "minimum_in_band_db", "first_at_or_below_minus_3db_mhz",
               "minimum_second_harmonic_rejection_db", "minimum_third_harmonic_rejection_db",
               "maximum_input_reflected_power_pct"),
              ((case, *spans[case], *(f"{v:.3f}" for v in summarize(points, *spans[case])))
               for case, points in responses.items()))
    plot(responses)
    write_csv(STUDY / "manifest.csv",
              ("run_id", "analysis", "command", "source_schematic", "switch_position",
               "c07_16_installed", "start_hz", "stop_hz", "step_hz", "points"),
              ((case, "linear AC", "uv run --with matplotlib python spice/tools/run_80307_operation.py", SCHEMATIC.name,
                position, "yes" if installed else "no", FREQUENCIES[0], FREQUENCIES[-1],
                GRID_HZ, len(FREQUENCIES)) for case, position, installed in cases))
    print(f"Wrote {len(cases)} sweeps of {len(FREQUENCIES)} points to {STUDY}")


if __name__ == "__main__":
    main()
