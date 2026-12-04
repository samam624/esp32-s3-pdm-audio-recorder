"""Per-mic 1/3-octave levels for calibration takes, with SNR against a silent take.

    python cal_levels.py TAKE [TAKE ...] [--silence SILENT_TAKE] [--out DIR]

TAKE is a take folder from the card (MMSA8_0012_table-P2-r1/) or one of its WAVs. A folder's parts are joined
in order. For each take it prints, per mic: clipping, broadband level, the 2-8 kHz and 8-16 kHz levels, and each
mic's 1/3-octave levels relative to the array median (the sensitivity spread on a bare-flex take). With
--silence, it also prints each mic's margin over the silent take in every band, and marks bands under 10 dB as
not usable. It writes one CSV per take to --out (default: an `analysis` folder next to the first take).

Levels are dBFS from a Welch PSD (8192-point Hann windows, 50% overlap, DC removed), integrated over each band.
The first and last 0.5 s of each take are skipped.
"""
import argparse
import csv
import glob
import os
import wave

import numpy as np

NFFT = 8192
TRIM_S = 0.5
CENTERS = [1000 * 2 ** (k / 3) for k in range(-6, 13)]  # 250 Hz ... 16 kHz, exact base-2 third octaves
NOMINAL = ["250", "315", "400", "500", "630", "800", "1k", "1.25k", "1.6k", "2k", "2.5k", "3.15k", "4k", "5k",
           "6.3k", "8k", "10k", "12.5k", "16k"]
WIDE = {"20-20k": (20, 20000), "2-8k": (2000, 8000), "8-16k": (8000, 16000)}
SNR_MIN_DB = 10.0


def take_files(path):
    if os.path.isdir(path):
        # *.wav and *.WAV both match the same file on Windows; keep each file once.
        found = glob.glob(os.path.join(path, "*.wav")) + glob.glob(os.path.join(path, "*.WAV"))
        files = sorted({os.path.normcase(os.path.abspath(f)): f for f in found}.values())
        if not files:
            raise SystemExit(f"no WAV files in {path}")
        return files
    return [path]


def load(path):
    parts, sr = [], None
    for f in take_files(path):
        with wave.open(f, "rb") as w:
            if w.getsampwidth() != 2:
                raise SystemExit(f"{f}: expected 16-bit PCM")
            sr, nch = w.getframerate(), w.getnchannels()
            parts.append(np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").reshape(-1, nch))
    x = np.concatenate(parts)
    trim = int(TRIM_S * sr)
    return x[trim:len(x) - trim], sr


def welch(x, sr):
    """One-sided PSD per channel in (full scale)^2 / Hz, full scale = 32768."""
    y = x.astype(np.float64) / 32768.0
    y -= y.mean(axis=0)
    win = np.hanning(NFFT)
    step = NFFT // 2
    starts = range(0, len(y) - NFFT + 1, step)
    acc = np.zeros((NFFT // 2 + 1, y.shape[1]))
    for s in starts:
        acc += np.abs(np.fft.rfft(y[s:s + NFFT] * win[:, None], axis=0)) ** 2
    psd = acc / (len(starts) * sr * np.sum(win ** 2))
    psd[1:-1] *= 2
    return np.fft.rfftfreq(NFFT, 1 / sr), psd


def band_db(f, psd, lo, hi):
    m = (f >= lo) & (f < hi)
    return 10 * np.log10(np.sum(psd[m], axis=0) * (f[1] - f[0]) + 1e-20)


def analyse(path):
    x, sr = load(path)
    f, psd = welch(x, sr)
    third = np.array([band_db(f, psd, c / 2 ** (1 / 6), c * 2 ** (1 / 6)) for c in CENTERS])  # bands x mics
    wide = {k: band_db(f, psd, lo, hi) for k, (lo, hi) in WIDE.items()}
    clip = np.mean((x == 32767) | (x == -32768), axis=0) * 100
    flat = x.std(axis=0) == 0
    return {"path": path, "dur": len(x) / sr, "nch": x.shape[1], "third": third, "wide": wide, "clip": clip,
            "flat": flat}


def name(path):
    return os.path.basename(os.path.normpath(path))


def report(r, sil):
    nch = r["nch"]
    print(f"\n=== {name(r['path'])}  ({r['dur']:.1f} s, {nch} ch) ===")
    hdr = "        " + "".join(f"  mic{m}" for m in range(nch))
    print(hdr)
    print("clip %  " + "".join(f"{c:6.3f}" if c else "     0" for c in r["clip"]).replace(" 0.000", "     0"))
    for k, v in r["wide"].items():
        print(f"{k:>7} " + "".join(f"{d:6.1f}" for d in v) + "  dBFS")
    if sil is not None:
        for k in ("2-8k", "8-16k"):
            print(f"{k:>7} " + "".join(f"{d:6.1f}" for d in r["wide"][k] - sil["wide"][k]) + "  dB over silence")
    for m in np.flatnonzero(r["flat"]):
        print(f"!! mic{m} is a flat line (no data)")

    rel = r["third"] - np.median(r["third"], axis=1, keepdims=True)
    print("\n1/3 octave, each mic minus the array median (dB)" +
          ("; * = under 10 dB over silence" if sil is not None else ""))
    print("   band " + "".join(f"  mic{m}" for m in range(nch)) + "   median dBFS" +
          ("   min margin" if sil is not None else ""))
    for i, lab in enumerate(NOMINAL):
        cells = []
        for m in range(nch):
            bad = sil is not None and r["third"][i, m] - sil["third"][i, m] < SNR_MIN_DB
            cells.append(f"{rel[i, m]:5.1f}{'*' if bad else ' '}")
        line = f"{lab:>7} " + "".join(cells) + f"   {np.median(r['third'][i]):7.1f}"
        if sil is not None:
            line += f"   {np.min(r['third'][i] - sil['third'][i]):7.1f}"
        print(line)


def write_csv(r, sil, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, name(r["path"]).removesuffix(".wav").removesuffix(".WAV") + "_levels.csv")
    with open(out, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["band", "center_hz", "mic", "level_dbfs", "rel_to_median_db", "margin_over_silence_db"])
        med = np.median(r["third"], axis=1)
        for i, (lab, c) in enumerate(zip(NOMINAL, CENTERS)):
            for m in range(r["nch"]):
                margin = "" if sil is None else f"{r['third'][i, m] - sil['third'][i, m]:.2f}"
                w.writerow([lab, f"{c:.1f}", m, f"{r['third'][i, m]:.2f}", f"{r['third'][i, m] - med[i]:.2f}", margin])
        for k, v in r["wide"].items():
            for m in range(r["nch"]):
                margin = "" if sil is None else f"{v[m] - sil['wide'][k][m]:.2f}"
                w.writerow([k, "", m, f"{v[m]:.2f}", f"{v[m] - np.median(v):.2f}", margin])
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("takes", nargs="+")
    ap.add_argument("--silence", help="silent take (phone in place, not playing) for the SNR margin")
    ap.add_argument("--out", help="folder for the CSVs (default: analysis/ next to the first take)")
    a = ap.parse_args()
    sil = analyse(a.silence) if a.silence else None
    if sil is not None:
        report(sil, None)
    out_dir = a.out or os.path.join(os.path.dirname(os.path.abspath(os.path.normpath(a.takes[0]))), "analysis")
    for t in a.takes:
        r = analyse(t)
        report(r, sil)
        print("CSV:", write_csv(r, sil, out_dir))


if __name__ == "__main__":
    main()
