"""Summary plots for the Dec 2026 bench calibration (data/cal_2026-12-03, see TAKE_LOG.md there).

    python cal_bench_plots.py [--data DIR] [--tunnel CSV] [--out DIR]

Writes four PNGs to --out (default: DATA/plots):
  1_bench_vs_tunnel_psd.png   bench white noise and room vs the steady 30/60 mph wing runs (2026-10-29)
  2_mic_sensitivity.png       per-mic sensitivity from the bare flex, normal and flipped orientation averaged
  3_seating_spread.png        how much reseating the flex moves each mic, without and with film
  4_film_foam_response.png    film and film+foam change against the open-hole test bed, one panel per mic

Bench levels use the same Welch PSD as cal_levels.py (dBFS^2/Hz, full scale 32768). Where a condition has its own
ambient take, the ambient band power is subtracted (capped at a 10 dB correction). Take numbers are listed below.
"""
import argparse
import csv
import glob
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Patch
from matplotlib.ticker import FixedLocator, FuncFormatter, NullLocator

import cal_levels as cl

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.normpath(os.path.join(HERE, "..", "data", "cal_2026-12-03"))
TUNNEL = os.path.normpath(os.path.join(HERE, "..", "data", "102926", "analysis", "wing_broadband_psd.csv"))

# ---- Takes (TAKE_LOG.md) ----
RAW_AMB = 14
RAW_P2, RAW_FLIP_P2 = [16, 19], [21, 22]
POS = ("P1", "P2", "P3")
BED = {"P1": [24, 28], "P2": [25, 30, 32, 33, 35, 36], "P3": [27, 31]}
BED_P2_FITS = [[25, 30], [32, 33], [35, 36]]          # day-1 original, day-1 refit, day-2 refit
FILM_AMB = 37
FILM_FITS = [{"P1": [38, 41], "P2": [39, 42], "P3": [40, 43]}, {"P1": [44], "P2": [45], "P3": [46]}]
FOAM_AMB = 48
FOAM = {"P1": [49], "P2": [50], "P3": [51]}
PORTS = [(2.0, 1.1), (2.4, 1.4), (1.6, 0.8), (2.0, 1.4), (2.4, 0.8), (1.6, 1.1), (2.4, 1.1), (2.0, 0.8)]  # D, d (mm)
DAMAGED = {0, 1}                                     # film went on badly at the front (user, 2026-12-04)
MODEL_LOSS = (-14.0, -6.0)                           # PORT_FILTER_PLAN.md film model, 30-120 N/m


def bed_amb(num):
    return 23 if num < 34 else 34


# ---- Style (light surface; validated: #257de0/#f47230/#00b894 all-pairs, #84b9f3->#1757ac ordinal) ----
INK, INK2, GRID, SURF = "#191919", "#666666", "#e6e6e6", "#ffffff"
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
BLUE_LIGHT, BLUE_DARK = "#84b9f3", "#1757ac"
NEUTRAL = "#8a8a8a"
BAND_FILL = "#ececec"
plt.rcParams.update({
    "font.size": 10, "text.color": INK, "axes.labelcolor": INK2, "axes.edgecolor": "#c8c8c8",
    "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6, "grid.linestyle": "-",
    "axes.axisbelow": True, "figure.facecolor": SURF, "axes.facecolor": SURF, "legend.frameon": False,
})


def fmt_hz(v, _pos):
    return f"{v / 1000:g}k" if v >= 1000 else f"{v:g}"


def log_freq_axis(ax, lo, hi, ticks):
    ax.set_xscale("log")
    ax.set_xlim(lo, hi)
    ax.xaxis.set_major_locator(FixedLocator(ticks))
    ax.xaxis.set_major_formatter(FuncFormatter(fmt_hz))
    ax.xaxis.set_minor_locator(NullLocator())


def titles(fig, title, subtitle, y=0.975):
    fig.text(0.012, y, title, ha="left", va="top", fontsize=14, fontweight="bold", color=INK)
    fig.text(0.012, y - 0.055, subtitle, ha="left", va="top", fontsize=9.5, color=INK2, linespacing=1.35)


# ---- Data ----
class Takes:
    def __init__(self, folder):
        self.folder = folder
        self.cache = {}

    def path(self, num):
        hits = glob.glob(os.path.join(self.folder, f"MMSA8_{num:04d}_*"))
        if len(hits) != 1:
            raise SystemExit(f"take {num:04d}: expected one folder in {self.folder}, found {len(hits)}")
        return hits[0]

    def psd(self, num, nfft=cl.NFFT):
        key = (num, nfft)
        if key not in self.cache:
            x, sr = cl.load(self.path(num))
            y = x.astype(np.float64) / 32768.0
            y -= y.mean(axis=0)
            win = np.hanning(nfft)
            acc = np.zeros((nfft // 2 + 1, y.shape[1]))
            starts = range(0, len(y) - nfft + 1, nfft // 2)
            for s in starts:
                acc += np.abs(np.fft.rfft(y[s:s + nfft] * win[:, None], axis=0)) ** 2
            p = acc / (len(starts) * sr * np.sum(win ** 2))
            p[1:-1] *= 2
            self.cache[key] = (np.fft.rfftfreq(nfft, 1 / sr), p)
        return self.cache[key]

    def bandpow(self, num, edges):
        f, p = self.psd(num)
        df = f[1] - f[0]
        return np.array([np.sum(p[(f >= lo) & (f < hi)], axis=0) * df for lo, hi in edges])

    def level(self, num, edges, amb=None):
        """Band levels (bands x mics, dBFS), with the ambient take's band power subtracted if given."""
        pw = self.bandpow(num, edges)
        if amb is not None:
            pw = np.maximum(pw - self.bandpow(amb, edges), 0.1 * pw)
        return 10 * np.log10(pw + 1e-30)

    def mean_level(self, nums, edges, amb):
        return np.mean([self.level(n, edges, amb(n) if callable(amb) else amb) for n in nums], axis=0)


THIRD_EDGES = [(c / 2 ** (1 / 6), c * 2 ** (1 / 6)) for c in cl.CENTERS]
THIRD_LABELS = cl.NOMINAL
OCT = [("1–2k", 1000, 2000), ("2–4k", 2000, 4000), ("4–8k", 4000, 8000), ("8–16k", 8000, 16000)]
OCT_EDGES = [(lo, hi) for _, lo, hi in OCT]


def film_vs_bed(T, edges, cond, cond_amb):
    """Mean over P1-P3 of (condition - open-hole BED), each ambient-subtracted. cond: list of {pos: takes} fits."""
    out = []
    for p in POS:
        c = np.mean([T.mean_level(fit[p], edges, cond_amb) for fit in cond], axis=0)
        b = T.mean_level(BED[p], edges, bed_amb)
        out.append(c - b)
    return np.mean(out, axis=0)


def fit_spread(levels_per_fit):
    """max - min across fits, per band and mic, after removing each fit's array-median shift."""
    rel = np.array([lv - np.median(lv, axis=1, keepdims=True) for lv in levels_per_fit])
    return rel.max(axis=0) - rel.min(axis=0)


# ---- Figures ----
def fig_bench_vs_tunnel(T, tunnel_csv, out):
    rows = list(csv.DictReader(open(tunnel_csv, newline="")))
    f_t = np.array([float(r["frequency_hz"]) for r in rows])
    tun = {s: np.array([[float(r[f"wing_{s}_mic{m}_dbfs2_per_hz"]) for m in range(8)] for r in rows]) for s in ("30", "60")}
    nfft = 2 * (len(f_t) - 1)                     # match the tunnel's frequency grid
    f_b, p_noise = T.psd(RAW_P2[0], nfft)
    p_noise = (p_noise + T.psd(RAW_P2[1], nfft)[1]) / 2
    p_amb = T.psd(RAW_AMB, nfft)[1]
    if not np.allclose(f_b, f_t):
        raise SystemExit("bench and tunnel frequency grids differ")
    bench = {"noise": 10 * np.log10(p_noise + 1e-30), "amb": 10 * np.log10(p_amb + 1e-30)}
    keep = (f_t >= 20) & (f_t <= 20000)

    # Gap between the 60 mph run and the bench noise, array medians, in a few bands (for the subtitle and log).
    def band_gap(lo, hi):
        m = (f_t >= lo) & (f_t < hi)
        t = 10 * np.log10(np.mean(10 ** (np.median(tun["60"][m], axis=1) / 10)))
        b = 10 * np.log10(np.mean(10 ** (np.median(bench["noise"][m], axis=1) / 10)))
        return t - b
    gaps = {k: band_gap(lo, hi) for k, lo, hi in (("1-2k", 1000, 2000), ("2-4k", 2000, 4000), ("4-8k", 4000, 8000),
                                                  ("8-16k", 8000, 16000))}
    lo_gap, hi_gap = min(gaps.values()), max(gaps.values())

    fig, ax = plt.subplots(figsize=(11.5, 6.2))
    fig.subplots_adjust(left=0.08, right=0.80, top=0.80, bottom=0.11)
    series = [("Tunnel, 60 mph", tun["60"], BLUE_DARK), ("Tunnel, 30 mph", tun["30"], BLUE_LIGHT),
              ("Bench, white noise", bench["noise"], ORANGE), ("Bench, room (phone off)", bench["amb"], NEUTRAL)]
    for name, d, col in series:
        med = np.median(d[keep], axis=1)
        ax.fill_between(f_t[keep], d[keep].min(axis=1), d[keep].max(axis=1), color=col, alpha=0.14, lw=0)
        ax.plot(f_t[keep], med, color=col, lw=1.6, label=name)
        ax.annotate(name, (20000, med[-1]), xytext=(6, 0), textcoords="offset points", va="center",
                    fontsize=9, color=INK, annotation_clip=False)
    log_freq_axis(ax, 20, 20000, (20, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000))
    ax.set_xlabel("Frequency (Hz)")
    ax.set_ylabel("PSD (dBFS²/Hz)")
    ax.legend(loc="lower left", fontsize=9)
    titles(fig, f"Bench noise is {lo_gap:.0f}–{hi_gap:.0f} dB quieter than the 60 mph run, with a different spectrum",
           "Median of the 8 mics (shaded: lowest to highest mic). Below about 400 Hz the phone adds nothing over the room. "
           f"Above 1 kHz the 60 mph run is\n{gaps['1-2k']:.0f} dB above the bench noise at 1–2 kHz, {gaps['4-8k']:.0f} dB at "
           f"4–8 kHz and {gaps['8-16k']:.0f} dB at 8–16 kHz. Tunnel: steady wing runs, 2026-10-29. Bench: bare flex on "
           "the floor, phone at P2.")
    fig.savefig(out, dpi=160)
    plt.close(fig)
    return gaps


def fig_sensitivity(T, out):
    bands = OCT[1:]
    edges = [(lo, hi) for _, lo, hi in bands]
    normal = T.mean_level(RAW_P2, edges, RAW_AMB)
    flip = T.mean_level(RAW_FLIP_P2, edges, RAW_AMB)
    sens = (normal + flip) / 2
    rel = sens - np.median(sens, axis=1, keepdims=True)

    fig, ax = plt.subplots(figsize=(10, 5.4))
    fig.subplots_adjust(left=0.08, right=0.98, top=0.77, bottom=0.12)
    ax.axhspan(-0.5, 0.5, color=BAND_FILL, lw=0, zorder=0)
    ax.text(-0.55, -0.5, "±0.5 dB", ha="left", va="bottom", fontsize=8.5, color=INK2)
    ax.axhline(0, color="#bdbdbd", lw=0.8, zorder=1)
    x = np.arange(8)
    for i, ((name, _, _), col) in enumerate(zip(bands, (BLUE, ORANGE, AQUA))):
        ax.plot(x + (i - 1) * 0.2, rel[i], "o", ms=7, color=col, mec=SURF, mew=1.5, label=name.replace("k", " kHz"),
                zorder=3)
    ax.annotate(" / ".join(f"{v:+.1f}" for v in rel[:, 0]) + " dB", (0, rel[:, 0].max()), xytext=(0, 12),
                textcoords="offset points", ha="center", fontsize=8.5, color=INK)
    spread = np.abs(rel[:, 1:]).max()
    ax.set_xticks(x, [f"mic{m}" for m in range(8)])
    ax.grid(axis="x", visible=False)
    ax.set_xlim(-0.6, 7.6)
    lim = max(1.6, np.abs(rel).max() + 0.4)
    ax.set_ylim(-lim, lim)
    ax.set_ylabel("Sensitivity vs array median (dB)")
    ax.legend(loc="upper right", ncol=3, fontsize=9, bbox_to_anchor=(1, 1.08))
    titles(fig, f"mic0 reads about 1 dB high; mic1–mic7 agree within ±{spread:.1f} dB",
           "Bare flex on the floor, white noise from P2. Each mic's level is the mean of the normal and the 180°-flipped "
           "orientation,\nwhich cancels the uneven sound field along the strip. This is the bench result to carry "
           "forward as a per-mic correction.")
    fig.savefig(out, dpi=160)
    plt.close(fig)
    return rel


def fig_seating(T, out):
    bed = fit_spread([T.mean_level(f, OCT_EDGES, bed_amb) for f in BED_P2_FITS])
    film = fit_spread([T.mean_level(fit["P2"], OCT_EDGES, FILM_AMB) for fit in FILM_FITS])
    vmax = 5.0
    cmap = matplotlib.colors.LinearSegmentedColormap.from_list(
        "blues", ["#f4f8fd", "#cce3fd", "#84b9f3", "#338ced", "#1b64be", "#0e3d7e"])

    fig, axes = plt.subplots(1, 2, figsize=(12, 4.6), sharey=True)
    fig.subplots_adjust(left=0.07, right=0.90, top=0.70, bottom=0.10, wspace=0.08)
    for ax, data, name in ((axes[0], bed, "No film: 3 fits"), (axes[1], film, "Film: 2 fits")):
        ax.pcolormesh(data, cmap=cmap, vmin=0, vmax=vmax, edgecolors=SURF, linewidth=2)
        for b in range(data.shape[0]):
            for m in range(8):
                v = data[b, m]
                ax.text(m + 0.5, b + 0.5, f"{v:.1f}", ha="center", va="center", fontsize=9,
                        color=SURF if v > 2.6 else INK)
        ax.set_xticks(np.arange(8) + 0.5, [f"mic{m}" for m in range(8)])
        ax.set_yticks(np.arange(4) + 0.5, [n.replace("k", " kHz") for n, _, _ in OCT])
        ax.grid(False)
        for s in ax.spines.values():
            s.set_visible(False)
        ax.tick_params(length=0)
        ax.set_title(name, loc="left", fontsize=11, fontweight="bold", color=INK)
    sm = plt.cm.ScalarMappable(cmap=cmap, norm=matplotlib.colors.Normalize(0, vmax))
    cax = fig.add_axes([0.915, 0.10, 0.012, 0.60])
    cb = fig.colorbar(sm, cax=cax)
    cb.outline.set_visible(False)
    cb.set_label("Spread between fits (dB)", color=INK2)
    titles(fig, "Reseating the flex moves some mics by 2–5 dB, so small port effects are lost in the noise",
           "Largest minus smallest level across refits of the flex at P2, after removing each fit's shared shift. The "
           "mics don't press into\nthe rough PETG pockets, so where each one ends up under its hole changes every time.")
    fig.savefig(out, dpi=160)
    plt.close(fig)
    return bed, film


def fig_film_foam(T, out):
    film = film_vs_bed(T, THIRD_EDGES, FILM_FITS, FILM_AMB)
    foam = film_vs_bed(T, THIRD_EDGES, [FOAM], FOAM_AMB)
    seat = fit_spread([T.mean_level(f, THIRD_EDGES, bed_amb) for f in BED_P2_FITS])
    sel = [i for i, c in enumerate(cl.CENTERS) if 790 <= c <= 16500]
    fc = np.array(cl.CENTERS)[sel]

    fig, axes = plt.subplots(2, 4, figsize=(14, 7.4), sharex=True, sharey=True)
    fig.subplots_adjust(left=0.06, right=0.99, top=0.78, bottom=0.09, hspace=0.32, wspace=0.08)
    for m, ax in enumerate(axes.flat):
        ax.axhspan(*MODEL_LOSS, facecolor="none", edgecolor="#c4c4c4", hatch="////", lw=0, zorder=0)
        ax.fill_between(fc, -seat[sel, m] / 2, seat[sel, m] / 2, color=BAND_FILL, lw=0, zorder=1)
        ax.axhline(0, color="#bdbdbd", lw=0.8, zorder=1)
        ax.plot(fc, film[sel, m], color=BLUE, lw=1.6, marker="o", ms=3.2, zorder=3)
        ax.plot(fc, foam[sel, m], color=ORANGE, lw=1.6, marker="o", ms=3.2, zorder=3)
        D, d = PORTS[m]
        ax.set_title(f"mic{m}", loc="left", fontsize=10.5, fontweight="bold", color=INK)
        ax.set_title(f"D {D:.1f} mm, d {d:.1f} mm" + ("  ·  film damaged" if m in DAMAGED else ""),
                     loc="right", fontsize=8.5, color=INK2)
        log_freq_axis(ax, 750, 17500, (1000, 2000, 4000, 8000, 16000))
        ax.set_ylim(-16, 12)
        if m % 4 == 0:
            ax.set_ylabel("Change vs open holes (dB)")
        if m >= 4:
            ax.set_xlabel("Frequency (Hz)")
    # Direct labels on one panel only (mic6: undamaged, the two lines are furthest apart at 3.15 kHz).
    a, k = axes.flat[6], cl.NOMINAL.index("3.15k")
    a.annotate("Film + foam", (cl.CENTERS[k], foam[k, 6]), xytext=(0, 9), textcoords="offset points", ha="center",
               fontsize=8.5, color=INK)
    a.annotate("Film", (cl.CENTERS[k], film[k, 6]), xytext=(0, -15), textcoords="offset points", ha="center",
               fontsize=8.5, color=INK)
    handles = [plt.Line2D([], [], color=BLUE, lw=1.6, marker="o", ms=3.2, label="Film (mean of 2 fits)"),
               plt.Line2D([], [], color=ORANGE, lw=1.6, marker="o", ms=3.2, label="Film + foam (1 fit)"),
               Patch(facecolor=BAND_FILL, label="Spread between no-film fits"),
               Patch(facecolor="none", edgecolor="#c4c4c4", hatch="////", label="Film loss the model predicted")]
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.06, 0.865), ncol=4, fontsize=9)
    titles(fig, "Film and foam fall well short of the predicted 6–14 dB: 0–4 dB below 2 kHz, and peaks at 2.5–6 kHz",
           "Change against the same test bed with open holes, 1/3 octaves, mean of phone positions P1–P3, ambient "
           "subtracted. The model predicted the loss across the\nwhole band (PORT_FILTER_PLAN.md). mic0 and mic1's film "
           "went on badly (wrinkled at the front), so their large peaks are most likely the loose film. 2026-12-04.")
    fig.savefig(out, dpi=160)
    plt.close(fig)
    return film, foam


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", default=DATA)
    ap.add_argument("--tunnel", default=TUNNEL)
    ap.add_argument("--out")
    a = ap.parse_args()
    out = a.out or os.path.join(a.data, "plots")
    os.makedirs(out, exist_ok=True)
    T = Takes(a.data)

    gaps = fig_bench_vs_tunnel(T, a.tunnel, os.path.join(out, "1_bench_vs_tunnel_psd.png"))
    print("60 mph minus bench noise (array median):", {k: round(v, 1) for k, v in gaps.items()})
    rel = fig_sensitivity(T, os.path.join(out, "2_mic_sensitivity.png"))
    print("sensitivity vs median (2-4k / 4-8k / 8-16k):")
    for m in range(8):
        print(f"  mic{m}: " + " / ".join(f"{v:+.1f}" for v in rel[:, m]))
    bed, film = fig_seating(T, os.path.join(out, "3_seating_spread.png"))
    print("seating spread max, no film / film:", round(float(bed.max()), 1), "/", round(float(film.max()), 1))
    fig_film_foam(T, os.path.join(out, "4_film_foam_response.png"))
    print("wrote", out)


if __name__ == "__main__":
    main()
