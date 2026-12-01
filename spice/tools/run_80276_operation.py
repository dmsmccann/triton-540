#!/usr/bin/env python3
"""Regenerate the isolated 80276 bias, signal-path, response and distortion study."""

from __future__ import annotations

import csv
import os
import re
import shutil
import subprocess
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from ngspice_raw import parse_ascii_raw


ROOT = Path(__file__).resolve().parents[2]
SCHEMATIC = ROOT / "80276_Final_Amp.kicad_sch"
STUDY = ROOT / "spice/studies/80276/operation"
WORK = ROOT / "spice/generated/80276-operation"
KICAD = os.environ.get("KICAD_CLI") or shutil.which("kicad-cli") or r"C:\Program Files\KiCad\10.0\bin\kicad-cli.exe"
NGSPICE = os.environ.get("NGSPICE_EXE") or shutil.which("ngspice") or r"C:\Tools\ngspice-46\Spice64\bin\ngspice_con.exe"
CARRIER = 14.2e6
COLORS = ("#254a77", "#b54a27", "#26816c", "#895899", "#99731a")
BIAS_CASES = {"low": 0.60, "intermediate": 0.64, "factory_idle": 0.70}


def command(args, cwd):
    completed = subprocess.run(args, cwd=cwd, text=True, capture_output=True)
    if completed.returncode:
        raise RuntimeError(f"{args}\n{completed.stdout}\n{completed.stderr}")


def csv_file(name, header, rows):
    with (STUDY / "data" / (name + ".csv")).open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def export_board():
    target = WORK / "export.cir"
    command([KICAD, "sch", "export", "netlist", "--format", "spice", "-o", str(target), str(SCHEMATIC)], ROOT)
    lines = target.read_text(encoding="utf-8").splitlines()
    includes = [line for line in lines if line.lower().startswith(".include ")]
    parts = {tokens[0]: tokens[1:] for line in lines if line and line[0] in "RCDQX" and (tokens := line.split())}
    if len(parts) != 38 or len(includes) != 3:
        raise ValueError("Expected 38 amplifier elements and three model includes")
    nodes = {
        "0": parts["XT76-1"][1],
        "rf_in": parts["XT76-1"][0],
        "rf_out": parts["XT76-3"][2],
        "t_control": parts["R76-9"][0],
        "bias_diode": parts["D76-2"][0],
        "bias": parts["C76-14"][0],
        "driver_supply": parts["XL76-6"][1],
        "final_supply": parts["XL76-1"][1],
        "q1_collector": parts["Q76-1"][0],
        "q2_collector": parts["Q76-2"][0],
        "q3_collector": parts["XQ76-3"][3],
        "q4_collector": parts["XQ76-4"][3],
    }
    if len(set(nodes.values())) != len(nodes) or nodes["0"] != "GND":
        raise ValueError("Expected distinct ports and collector nodes with common GND")
    aliases = {old: new for new, old in nodes.items()}
    parts = {ref: [aliases.get(item, item) for item in args] for ref, args in parts.items()}
    for ref, index, expected in [
        ("XT76-3", 3, "0"), ("XQ76-3", 0, "0"), ("XQ76-3", 2, "0"),
        ("XQ76-4", 0, "0"), ("XQ76-4", 2, "0"), ("D76-2", 1, "0"),
        ("C76-14", 1, "0"), ("XR76-11", 2, "0"),
    ]:
        if parts[ref][index] != expected:
            raise ValueError(f"{ref} pin map changed")
    return includes, parts


def fixture(drive=0.0, bias=0.70, keyed=False):
    def pulse(receive, transmit):
        return f"PWL(0 {receive} 100u {receive} 110u {transmit} 1100u {transmit} 1110u {receive} 2200u {receive})"

    t = pulse(0.2, 10.4) if keyed else "10.4"
    b = pulse(0, 0.70) if keyed else str(bias)
    d = pulse(0, 0.60) if keyed else "0.60"
    return [
        "Vdriver driver_supply 0 13.8", "Vfinal final_supply 0 13.8",
        f"Vt t_control 0 {t}", f"Vbias bias 0 {b}", f"Vdiode bias_diode 0 {d}",
        f"Vrf source 0 DC 0 AC 1 SIN(0 {drive:g} {CARRIER:g})",
        "Rsource source rf_in 50", "Rload rf_out 0 50",
    ]


class Study:
    def __init__(self, includes, parts):
        self.includes = includes
        self.parts = parts
        self.manifest = []

    def run(self, name, analysis, purpose, *, drive=0.0, bias=0.70, keyed=False,
            position=None, feedback=None, winding_scale=None, coupling=None, sense=False, method="trap", measure_names=()):
        parts = {ref: args.copy() for ref, args in self.parts.items()}
        extra = []
        if position is not None:
            parts["XR76-11"] = [arg for arg in parts["XR76-11"] if not arg.upper().startswith("POS=")]
            parts["XR76-11"].append(f"POS={position:.4f}")
        if feedback:
            refs = {"driver": ("R76-1", "R76-2"), "final": ("R76-6", "R76-7")}[feedback]
            for i, ref in enumerate(refs):
                node = parts[ref][0]
                isolated = f"feedback_{i}"
                parts[ref][0] = isolated
                extra.append(f"Loff{i} {node} {isolated} 100m")
        if winding_scale is not None:
            for ref, base in (("XT76-1", 4e-6), ("XT76-2", 1e-6), ("XT76-3", 12.25e-6)):
                parts[ref].append(f"LS={base * winding_scale**2:.10g}")
                parts[ref].append(f"KK={coupling:g}")
        if sense:
            for i in (3, 4):
                collector = parts[f"XQ76-{i}"][3]
                device = f"q{i}_device"
                parts[f"XQ76-{i}"][3] = device
                extra.append(f"Vsense{i} {collector} {device} 0")
        deck = WORK / f"{name}.cir"
        log = WORK / f"{name}.log"
        raw = WORK / f"{name}.raw"
        statements = [" ".join([ref, *args]) for ref, args in parts.items()]
        deck.write_text("\n".join([
            f"80276 {purpose}", *self.includes, *statements, *extra,
            *fixture(drive, bias, keyed), analysis, f".options filetype=ascii method={method}", ".end", "",
        ]), encoding="utf-8")
        output = [] if measure_names else ["-r", str(raw)]
        command([NGSPICE, "-b", "-o", str(log), *output, str(deck)], WORK)
        message = log.read_text(encoding="utf-8", errors="replace")
        if re.search(r"(?im)^\s*(?:warning|error)\b|aborted|failed", message):
            raise RuntimeError(f"{name}\n{message}")
        analysis_line = next(line for line in analysis.splitlines()
                             if line.lstrip(".").startswith(("op", "dc", "tran", "ac")))
        self.manifest.append((name, analysis_line, purpose))
        if measure_names:
            readings = {}
            for key in measure_names:
                match = re.search(rf"(?m)^{key}\s*=\s*(\S+)", message)
                if not match:
                    raise ValueError(f"{name}: missing {key}")
                readings[key] = float(match[1])
            return readings
        names, rows = parse_ascii_raw(raw)
        values = np.asarray(rows)
        if not len(rows) or not np.all(np.isfinite(values)):
            raise ValueError(f"{name} did not produce finite data")
        return dict(zip(names, values.T))

    def bias(self, metrics):
        key_analysis = ".save v(t_control) v(bias) v(bias_diode) i(vdriver) i(vfinal) v(rf_out)\n.tran 5n 2.2m 0 5n"
        keep = np.linspace(0, .0022, 4401)
        for method in ("gear", "trap"):
            data = self.run(f"keying-{method}", key_analysis, f"imposed 10 us edges, {method} integration",
                            keyed=True, method=method)
            t = data["time"].real
            driver = -data["i(vdriver)"].real
            final = -data["i(vfinal)"].real
            for name, target in (("receive", 50e-6), ("transmit", 1e-3), ("return_to_receive", 2e-3)):
                metrics.extend([(f"bias.{method}.{name}.driver", np.interp(target, t, driver)*1000, "mA"),
                                (f"bias.{method}.{name}.final", np.interp(target, t, final)*1000, "mA")])
            metrics.append((f"bias.{method}.peak_final_current", np.max(final), "A"))
            steady_window = (t >= .0009) & (t <= .001)
            metrics.append((f"bias.{method}.no_drive_out_vpp", np.ptp(data["v(rf_out)"].real[steady_window]), "V"))
            values = [data[k].real for k in ("v(t_control)", "v(bias)", "v(bias_diode)")]
            csv_file(f"keying-{method}", ["time_s", "T_V", "BIAS_V", "BIAS_DIODE_V", "driver_A", "final_A", "OUT_V"],
                     zip(keep, *(np.interp(keep, t, a) for a in (*values, driver, final, data["v(rf_out)"].real))))
        for name, bias in (("off", 0.0), ("nominal", 0.70)):
            steady = self.run(f"final-idle-{name}", ".op", "steady final bias with no RF", bias=bias)
            metrics.append((f"bias.dc_{name}_final", -steady["i(vfinal)"][0].real, "A"))
        fine = self.run("keying-fine", """.save v(rf_out) i(vfinal)
.control
tran 1n 2.2m 0 1n
let rail = -i(vfinal)
meas tran peak MAX rail FROM=0 TO=2.2m
meas tran tx_min MIN rail FROM=.9m TO=1m
meas tran tx_max MAX rail FROM=.9m TO=1m
meas tran rx_min MIN rail FROM=2m TO=2.1m
meas tran rx_max MAX rail FROM=2m TO=2.1m
meas tran no_drive_out PP v(rf_out) FROM=.9m TO=1m
.endc""", "full imposed keying cycle at finer timestep", keyed=True,
                        measure_names=("peak", "tx_min", "tx_max", "rx_min", "rx_max", "no_drive_out"))
        for name, value in fine.items():
            metrics.append((f"bias.fine.{name}", value, "V" if name == "no_drive_out" else "A"))
        t = keep
        driver = np.interp(keep, data["time"].real, driver)
        final = np.interp(keep, data["time"].real, final)
        settings = np.r_[np.linspace(.75, .97, 23), .875]
        settings.sort()
        trim = []
        for position in settings:
            d = self.run(f"trim-{position:.3f}", ".op", "R76-11 transmit-bias sweep", position=position)
            trim.append(-d["i(vdriver)"][0].real * 1000)
        csv_file("driver-trim", ["position", "driver_mA"], zip(settings, trim))
        trim_values = np.interp([8, 4], trim[::-1], settings[::-1])
        metrics.extend([("bias.trim_at_8mA", trim_values[0], "fraction"),
                        ("bias.trim_at_4mA", trim_values[1], "fraction")])
        b = self.run("final-bias", ".dc Vbias 0 .75 .005", "final bias voltage sweep")
        bv, current = b["v(bias)"].real, -b["i(vfinal)"].real
        csv_file("final-bias", ["bias_V", "final_A"], zip(bv, current))
        metrics.append(("bias.voltage_at_0.5A", np.interp(.5, current, bv), "V"))
        fig, axes = plt.subplots(1, 3, figsize=(12, 3.45), layout="constrained")
        axes[0].plot(t*1e3, final, color=COLORS[1], label="Final supply")
        twin = axes[0].twinx()
        twin.plot(t*1e3, driver*1e3, color=COLORS[0], label="Driver supply")
        twin.set_ylabel("Driver current (mA)", color=COLORS[0])
        axes[0].set(xlabel="Time (ms)", ylabel="Final current (A)", title="Keying with RF drive off")
        axes[0].yaxis.label.set_color(COLORS[1])
        axes[1].plot(settings, trim, "o-", color=COLORS[0], markersize=2.5)
        axes[1].axhspan(4, 8, alpha=.15, color=COLORS[2], label="Factory idle range")
        axes[1].set(xlabel="R76-11 model position", ylabel="Driver current (mA)", title="Driver bias adjustment")
        axes[1].legend(fontsize=8)
        axes[2].plot(bv, current, color=COLORS[1])
        axes[2].axhline(.5, color=COLORS[2], ls="--", label="Factory current increase")
        axes[2].set(xlabel="BIAS pin voltage (V)", ylabel="Final current (A)", title="Final bias adjustment", xlim=(.55, .75))
        axes[2].legend(fontsize=8)
        save(fig, "bias-and-keying")

    def signal_path(self, metrics):
        wave = self.run("signal-path", ".tran 0.5n 12u 0 0.5n", "14.2 MHz nominal transmit RF", drive=.010)
        ts, sampled = rf_window(wave, (
            "v(rf_in)", "v(rf_out)", "v(q1_collector)", "v(q2_collector)",
            "v(q3_collector)", "v(q4_collector)",
        ))
        pin_names = ["IN_V", "OUT_V", "Q76_1_collector_V", "Q76_2_collector_V",
                     "Q76_3_collector_V", "Q76_4_collector_V"]
        csv_file("signal-path", ["time_s", *pin_names], zip(ts, *sampled))
        components = np.fft.rfft(sampled, axis=1)[:, 10]
        for name, sample in zip(pin_names, sampled):
            metrics.append((f"rf.{name}.vpp", np.ptp(sample), "V"))
        for name, a, b in [("driver", 2, 3), ("final", 4, 5)]:
            metrics.append((f"rf.{name}.phase_difference", abs(np.angle(components[a]/components[b], deg=True)), "degrees"))
        metrics.append(("rf.loaded_voltage_ratio", abs(components[1]/components[0]), "V/V"))
        fig, axes = plt.subplots(3, 1, sharex=True, figsize=(7.8, 7), layout="constrained")
        time_ns = (ts - ts[0])*1e9
        stop = 3*256
        for ax, pair, labels, title, scale, ylabel in [
            (axes[0], (0, 1), ("IN", "OUT"), "Board pins", 1000, "Voltage (mV)"),
            (axes[1], (2, 3), ("Q76-1", "Q76-2"), "Driver collectors • simulation only", 1000, "AC voltage (mV)"),
            (axes[2], (4, 5), ("Q76-3", "Q76-4"), "Final collectors • simulation only", 1000, "AC voltage (mV)"),
        ]:
            for index, label, color in zip(pair, labels, COLORS):
                y = sampled[index] if ax is axes[0] else sampled[index] - sampled[index].mean()
                ax.plot(time_ns[:stop], scale*y[:stop], color=color, label=label)
            ax.set(ylabel=ylabel, title=title)
            ax.legend(loc="upper right", fontsize=8)
        axes[-1].set_xlabel("Time from start of window (ns)")
        save(fig, "push-pull-signal-path")

    def response(self, metrics):
        cases = {
            "factory": ("Factory topology", {}),
            "driver_feedback_rf_open": ("Driver RF feedback suppressed", {"feedback": "driver"}),
            "final_feedback_rf_open": ("Final RF feedback suppressed", {"feedback": "final"}),
            "lower_ratio_coupling": ("0.75× secondary ratios, K = 0.970", {"winding_scale": .75, "coupling": .970}),
            "higher_ratio_coupling": ("1.25× secondary ratios, K = 0.995", {"winding_scale": 1.25, "coupling": .995}),
        }
        fig, axes = plt.subplots(2, 1, sharex=True, figsize=(8, 6.6), layout="constrained")
        rows = []
        for (case, (label, changes)), color in zip(cases.items(), COLORS):
            data = self.run(case, ".ac lin 266 3.5meg 30meg", label, **changes)
            f = data["frequency"].real * 1e-6
            ratio = data["v(rf_out)"]/data["v(rf_in)"]
            gain = 20*np.log10(abs(ratio))
            axes[0 if "ratio" not in case else 1].plot(f, gain, label=label, color=color)
            if case == "factory":
                axes[1].plot(f, gain, label=label, color=color)
            rows.extend(zip([case]*len(f), f, gain, np.angle(ratio, deg=True)))
            for freq in (3.5, 7.0, 14.2, 21.0, 28.0, 30.0):
                metrics.append((f"ac.{case}.{freq:g}MHz", np.interp(freq, f, gain), "dB"))
        csv_file("broadband", ["case", "frequency_MHz", "out_over_in_dB", "out_minus_in_phase_deg"], rows)
        for ax, title in zip(axes, ("Effect of removing RF feedback", "Sensitivity to assumed magnetics")):
            ax.set(ylabel="OUT / IN (dB)", title=title)
            ax.legend(fontsize=8)
        axes[-1].set_xlabel("Frequency (MHz)")
        save(fig, "broadband-feedback")

    def distortion(self, metrics):
        rows, waves = [], []
        drive = .10
        for name, bias in BIAS_CASES.items():
            op = self.run(f"distortion-idle-{name}", ".op", "no-drive final idle at selected bias", bias=bias)
            data = self.run(f"distortion-{name}", ".tran 0.5n 12u 0 0.5n", "14.2 MHz fixed-drive crossover comparison",
                            drive=drive, bias=bias, sense=True)
            ts, a = rf_window(data, ("v(rf_in)", "v(rf_out)", "i(vsense3)", "i(vsense4)"))
            fft = np.fft.rfft(a[1])
            peak = 2*abs(fft[10:101:10])/a.shape[1]
            harmonics = 20*np.log10(np.maximum(peak/peak[0], 1e-15))
            thd = 100*np.linalg.norm(peak[1:])/peak[0]
            phase = 2*np.pi*CARRIER*(ts-ts[0])
            fundamental = 2*np.real(fft[10]*np.exp(1j*phase))/a.shape[1]
            residual = a[1]-a[1].mean()-fundamental
            idle = -op["i(vfinal)"][0].real
            rows.extend((name, bias, n, v, hd) for n, (v, hd) in enumerate(zip(peak, harmonics), 1))
            waves.extend(zip([name]*len(ts), ts, *a, fundamental, residual))
            for key, val, unit in [
                ("idle", idle, "A"), ("output_vpp", np.ptp(a[1]), "V"),
                ("h3", harmonics[2], "dBc"), ("thd_h2_to_h10", thd, "%"),
                ("both_below_10mA", 100*np.mean((abs(a[2]) < .010) & (abs(a[3]) < .010)), "%"),
            ]:
                metrics.append((f"distortion.{name}.{key}", val, unit))
        csv_file("distortion-harmonics", ["case", "bias_V", "harmonic", "out_V_peak", "relative_dBc"], rows)
        csv_file("distortion-waveforms",
                 ["case", "time_s", "IN_V", "OUT_V", "Q76_3_collector_A", "Q76_4_collector_A",
                  "OUT_fundamental_V", "OUT_residual_V"], waves)
        fig, axes = plt.subplots(3, 2, sharex=True, figsize=(9, 7.2), layout="constrained")
        axes[1, 0].sharey(axes[1, 1])
        for col, name in enumerate(("low", "factory_idle")):
            arr = np.array([row[1:] for row in waves if row[0] == name])[:512].T
            t = (arr[0]-arr[0, 0])*1e9
            axes[0, col].plot(t, arr[2], color=COLORS[0], label="OUT")
            axes[0, col].plot(t, arr[5], color=COLORS[1], ls="--", label="Fundamental")
            fundamental_peak = np.max(abs(arr[5]))
            axes[1, col].plot(t, 100*arr[6]/fundamental_peak, color=COLORS[3])
            axes[2, col].plot(t, arr[3]*1000, color=COLORS[0], label="Q76-3")
            axes[2, col].plot(t, arr[4]*1000, color=COLORS[1], label="Q76-4")
            axes[0, col].set_title(f"{BIAS_CASES[name]:.2f} V at BIAS")
            axes[0, col].legend(fontsize=8)
            axes[2, col].legend(fontsize=8)
            axes[2, col].set_xlabel("Time from start of window (ns)")
        axes[0, 0].set_ylabel("OUT (V)")
        axes[1, 0].set_ylabel("OUT residual (% of carrier peak)")
        axes[2, 0].set_ylabel("Collector current (mA)")
        save(fig, "bias-and-distortion")


def rf_window(data, names):
    """Resample an exact ten-cycle window for phase and harmonic analysis."""
    t = data["time"].real
    end = t[-1]
    period = 1/CARRIER
    ts = end - 10*period + np.arange(2560)*period/256
    return ts, np.array([np.interp(ts, t, data[name].real) for name in names])


def save(fig, name):
    for axis in fig.axes:
        axis.grid(alpha=.18)
    fig.savefig(STUDY / "figures" / (name + ".png"), dpi=155)
    plt.close(fig)


def main():
    for folder in (WORK, STUDY / "figures", STUDY / "data"):
        folder.mkdir(parents=True, exist_ok=True)
    study = Study(*export_board())
    metrics = []
    study.bias(metrics)
    study.signal_path(metrics)
    study.response(metrics)
    study.distortion(metrics)
    csv_file("summary", ["metric", "value", "unit"], metrics)
    with (STUDY / "manifest.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["case", "analysis", "fixture"])
        writer.writerows(study.manifest)
    print(f"80276: {len(study.manifest)} ngspice runs completed; evidence in {STUDY.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
