# Calibration session, 2026-12-03 to 2026-12-04

Bench acoustic calibration of the 8-mic flex: bare flex (RAW), in the NACA 4415 port test bed with no film (BED), the same test bed with Monokote (FILM), then with popfilter foam added (FILM_FOAM). Each mic's change between conditions is that port's effect.

**Closed 2026-12-04.** See [Conclusion](#conclusion-experiment-closed-2026-12-04).

## Setup

- **Array:** on the vinyl-tile floor along a grout line under the lab bench edge, within a few cm of directly below it. Bare flex lies mics up; the board and battery are at the mic0 end.
- **Source:** iPhone lying flat on the bench, bottom speaker overhanging the edge, about 3 ft above the floor. Tape marks on the edge: **P1** above mic1, **P2** above mic3–mic4, **P3** above mic6.
- **Signal:** `source/white_noise_48k_stereo_10min.wav` (uniform white noise, independent L/R, −10.8 dBFS RMS) from the Files app, iPhone volume at **max**.
- **Recorder:** on battery (3.83 V at the start), controlled over Bluetooth from the laptop. Takes are 30 s, ambient takes 20–60 s.
- **Flip:** board, flex and battery turned 180° along the same line, keeping the strip's middle under P2.

## Takes

| Takes | Condition | Notes |
|---|---|---|
| 0014 | RAW ambient | Phone in place, not playing |
| 0015–0020 | RAW P1/P2/P3, r1 and r2 | Good |
| 0021–0022 | RAW flip at P2, r1 and r2 | Good |
| 0023 | BED ambient | Test bed in place, phone not playing |
| 0024, 0025, 0027, 0028, 0030, 0031 | BED P1/P2/P3, r1 and r2 | Good |
| 0032–0033 | BED refit at P2, r1 and r2 | Flex taken out and refitted |
| 0026, 0029 | BED, in `excluded/` | Second takes named `BED_p2_r1` (talking during the take) and `BED_p1_r2` (user: incorrect). Not used |

## Bare-flex result

- No clipping. Margin over ambient: about 32 dB at 2–8 kHz and 29 dB at 8–16 kHz. Usable from 630 Hz to 16 kHz.
- **Sensitivity** (mean of the normal and flipped orientations, relative to the array median): mic1–mic7 within ±0.5 dB. **mic0 about +1 dB** (+1.0 / +0.9 / +0.7 dB at 2–4k / 4–8k / 8–16k).
- **Repeatability with the phone repositioned:** P2 within 0.1 dB, P1 within 0.4 dB. P3 was up to 1.5 dB at 8–16 kHz.
- **Source stability at max volume:** array level stayed within about ±0.3 dB (2–4k) and ±0.5 dB (4–8k) over the 8 minutes of takes.
- **Sound field:** in the normal orientation, the mic0 end gets about 1.5–2 dB more sound than the mic7 end above 4 kHz. The flip average cancels it.

## Test-bed result (no film)

- No clipping. Margin over the BED ambient: at least 25 dB at 1–8 kHz and 19–21 dB at 8–16 kHz.
- **Source level after the break:** the first BED takes were about 0.5–1 dB louder at 2–8 kHz than the later ones, uniformly on every mic, then the level held steady. Most likely the phone's speaker warming up at max volume after being paused during assembly.
- **Refit (P2):** most mics within ±0.6 dB of the original fit. **mic6 +0.9 to +1.0 dB and mic7 +1.9 to +2.2 dB at 4–8 kHz**, so the seating at the mic6–mic7 end is the least repeatable.
- **BED − RAW per mic** (same positions, mean of P1–P3, dB):

  | Band | mic0 | mic1 | mic2 | mic3 | mic4 | mic5 | mic6 | mic7 |
  |---|---|---|---|---|---|---|---|---|
  | 1–2k | +0.6 | −4.2 | −7.9 | −6.5 | −4.2 | −1.5 | +0.3 | +1.4 |
  | 2–4k | −0.0 | −8.0 | −2.5 | −3.5 | −6.9 | −9.4 | −5.0 | +0.2 |
  | 4–8k | +0.1 | −3.9 | −3.1 | −2.2 | −0.1 | −0.4 | −1.7 | +0.2 |
  | 8–16k | −1.7 | −6.0 | −8.4 | −6.6 | −5.8 | −5.5 | −5.8 | +3.0 |

  This is **not the port response alone.** The biggest changes below 4 kHz are on the mics that sit highest on the block (port heights from `testbed_design.json`: mic2 34 mm, mic3 33 mm, mic1 and mic4 29 mm, mic5 22 mm). The low end mics barely change (mic0 16 mm, mic7 4 mm). The block lifts the mics off the floor, so the floor reflection reaches each mic with a different delay. A port this small with a sealed cavity should be close to flat at 1–4 kHz. A floor-reflection model with no port in it reproduces the measured 1–2 kHz pattern almost exactly (correlation 0.99). Hole diameter and depth show no relationship to the change in any band (|r| ≤ 0.5 with 8 mics, i.e. none). As expected: an open 1.6–2.4 mm hole through about 1 mm of skin resonates around 20 kHz or higher, so it is close to transparent across the band. Hole size only matters once the film is on (loss depends on d/D²). FILM ÷ BED is the clean comparison, because only the film changes.
- **Open-hole loss:** none measurable at 1–8 kHz. mic0 and mic7 sit lowest on the block (16 mm and 4 mm), so the height effect barely reaches them, and both changed by 1.4 dB or less across 1–8 kHz. The middle mics' changes are explained by height, but a 1–3 dB hole loss could hide under that. **8–16 kHz is unresolved:** mic1–mic6 dropped 5–8 dB and mic7 rose 3 dB, which could be the holes (rough walls, gasket edges) or diffraction around the narrow block. Practical upshot: open holes won't reduce clipping in the tunnel; attenuation has to come from the film.

## Day 2 (2026-12-04): bridge takes

| Takes | Condition | Notes |
|---|---|---|
| 0034 | BED ambient | Day 2, phone in place, not playing |
| 0035–0036 | BED P2, r1 and r2 | Day 2 bridge takes. Good |

The card names carry `12426`. Copied from the SD card into this folder. The flex was taken out and refitted before these takes (user), so day 2 is a third fit, not the day-1 refit left in place.

- No clipping. Margin over ambient as on day 1: 28–32 dB at 2–8 kHz, 19–28 dB at 8–16 kHz (mic2 lowest).
- **Takes repeat:** r1 vs r2 within 0.2 dB at 1–4 kHz and 8–16 kHz, 0.5 dB at 4–8 kHz.
- **Source and placement held:** the whole array is 0.1–0.6 dB quieter than day 1, the same on every mic. The floor-reflection pattern at 1–2 kHz is unchanged, so the phone and the block are where they were.
- **Seating did not hold.** With the common shift removed, day 2 vs day 1's refit: within ±0.7 dB at 1–2 kHz and within about ±1 dB at 2–8 kHz, except **mic7 −3.3 dB at 4–8 kHz** and mic6 −1.1 dB. At 8–16 kHz, **mic7 −4.0, mic5 +3.3**, mic2 −1.2 dB.
- These are resonances moving, not gain changes. mic7's 6–10 kHz peak dropped about 4 dB while its 12.5–16 kHz rose 3–6 dB, and mic5 grew a peak at 8–10 kHz. That is the air gap between mic and skin, or the gasket seal, changing between fits.
- **Fit-to-fit spread**, over the three BED fits at P2 (day 1 original, day 1 refit, day 2), max − min per mic after removing the common shift:

  | Band | mic0 | mic1 | mic2 | mic3 | mic4 | mic5 | mic6 | mic7 |
  |---|---|---|---|---|---|---|---|---|
  | 1–2k | 0.8 | 0.2 | 0.8 | 0.3 | 0.3 | 0.3 | 0.5 | 0.4 |
  | 2–4k | 1.1 | 0.6 | 0.7 | 0.4 | 0.4 | 0.6 | 0.4 | 0.7 |
  | 4–8k | 0.4 | 0.9 | 0.7 | 1.4 | 1.2 | 0.5 | 0.8 | **3.0** |
  | 8–16k | 0.7 | 0.7 | **1.9** | 0.9 | 0.2 | **2.6** | 0.8 | **4.7** |

- **What it means for the film result:** the plan expects film losses of about 6–14 dB (`reference/PORT_FILTER_PLAN.md`). At 1–8 kHz, seating scatter is about 1 dB, small next to that. At 8–16 kHz on mic2, mic5 and mic7, and at 4–8 kHz on mic7, it is a large part of the effect. Under film, the trapped air volume sets part of the loss, so seating may matter more with film on than it did here.
- **Why seating is hard (user, 2026-12-04):** the mics don't press into their PETG pockets. The inside of the block printed rough (no supports), and the channel is too narrow to reach into. During assembly only the back of the flex is visible.

## Film, fit 1 (2026-12-04)

| Takes | Condition | Notes |
|---|---|---|
| 0037 | FILM ambient | Monokote on, phone not playing |
| 0038–0043 | FILM fit 1, P1/P2/P3, r1 and r2 | 13:39–13:43 |

Holes not measured before ironing, so nominal D is used. The tone fit check was not run (no `CAL.CSV` on the card).

**Film damaged at the front (user, 2026-12-04):** the film went on badly at the leading-edge end (mic0/mic1), wrinkled and bubbled where it wraps the edge. See `photos/film_front_end_2026-12-04.jpg`. **mic0 and mic1 film results are not representative** of a properly applied skin, and their 2.5–4 kHz peaks are most likely this loose film. The photo also shows wrinkles further along, so the rest of the film may not be tight either.

- No clipping. Margin over ambient is about the same as without film: 27–32 dB at 2–8 kHz, 18–33 dB at 8–16 kHz.
- r1 vs r2 within 1.4 dB at 2–4 kHz and 1.8 dB at 4–8 kHz, looser than without film (0.5 dB). The film may still have been settling.
- **The film barely attenuates.** FILM − BED, 1/3 octave, mean of P1–P3, each condition's ambient subtracted (BED at P2 = mean of all three fits; P1/P3 = original fit). Rows are consistent across positions to within 1–2 dB, and up to about 4 dB at 8–16 kHz:

  | Band | mic0 | mic1 | mic2 | mic3 | mic4 | mic5 | mic6 | mic7 |
  |---|---|---|---|---|---|---|---|---|
  | 1k | +0.2 | +0.7 | −0.7 | −5.3 | −2.7 | −0.5 | +0.2 | +0.3 |
  | 1.6k | +1.4 | +2.4 | −3.8 | −2.8 | −4.0 | −2.6 | +0.5 | +0.4 |
  | 2.5k | +4.0 | **+9.1** | +0.8 | +1.2 | −0.6 | −2.2 | −0.7 | +0.4 |
  | 3.15k | +4.6 | +4.8 | +0.2 | +2.3 | +2.7 | −0.1 | +0.8 | +0.5 |
  | 4k | +4.3 | +0.7 | −1.3 | +0.4 | +1.8 | +0.6 | +2.0 | +0.2 |
  | 6.3k | −0.1 | −0.2 | −1.0 | −1.6 | −1.3 | −4.4 | −0.6 | +3.7 |
  | 8k | −2.8 | +1.1 | −1.8 | −2.9 | −2.8 | −6.1 | −1.9 | +1.9 |
  | 12.5k | −3.0 | −4.4 | −6.9 | −4.8 | −5.0 | −1.7 | −0.1 | +0.6 |
  | 16k | −2.9 | −1.8 | −7.2 | −4.5 | −6.4 | −1.6 | −0.9 | −1.0 |

  | Nominal | mic0 | mic1 | mic2 | mic3 | mic4 | mic5 | mic6 | mic7 |
  |---|---|---|---|---|---|---|---|---|
  | D (mm) | 2.0 | 2.4 | 1.6 | 2.0 | 2.4 | 1.6 | 2.4 | 2.0 |
  | d (mm) | 1.1 | 1.4 | 0.8 | 1.4 | 0.8 | 1.1 | 1.1 | 0.8 |

- **What it looks like:** the film behaves as a mass over each hole, which resonates in the 2.5–6 kHz band, rather than a stiff membrane that sets a flat loss. The peaks repeat across positions and across fits 1 and 2, and differ from mic to mic, so they are in the ports, not the source. (Corrected after the foam run: the ambient takes are no evidence either way. Room noise at 1–4 kHz on mic0 rose 5 dB from BED to FILM ambient, then fell 4.5 dB from FILM to FOAM ambient. That is the room changing, not the ports.) The model in `reference/PORT_FILTER_PLAN.md` predicts 6–14 dB at 25–120 N/m. Near 0 dB at 1 kHz would need film tension of only a few N/m over a hole-sized window. That points to film that is slack, or not bonded right up to each hole edge (a bigger free window, compliance ∝ R⁴). It could instead mean sound reaches the mics from inside the block, past pockets that don't seal.
- **For the tunnel:** mic0 and mic1 are the mics that clip, and as applied they get **louder** at 2.5–4 kHz and no quieter below 1.25 kHz.

## Film, fit 2 (2026-12-04)

| Takes | Condition | Notes |
|---|---|---|
| 0044–0046 | FILM fit 2, P1/P2/P3, one take each | Flex pulled and reseated after fit 1, 13:47–13:49 |

- No clipping, and margins are the same as fit 1.
- **Fit 2 confirms fit 1.** Fit 2 − fit 1, with the common shift removed (+0.3 to +1.0 dB, the phone or the film settling): within about ±1.2 dB at 1–5 kHz on most mics. The exceptions are **mic6 up to +3 dB** (2.5k, 6.3–8k), mic3 +2.2 dB at 1k, mic5 +2.1 dB at 2k, and mic7 +2.7 dB at 5k. At 6.3–10 kHz, mic1 moved −3.5 to −4 dB.
- FILM − BED, mean of fits 1 and 2, P1–P3 (dB):

  | Band | mic0 | mic1 | mic2 | mic3 | mic4 | mic5 | mic6 | mic7 |
  |---|---|---|---|---|---|---|---|---|
  | 1k | +0.2 | +0.4 | −0.7 | −4.1 | −2.0 | −0.4 | +0.3 | +0.3 |
  | 1.6k | +1.4 | +2.1 | −3.7 | −2.3 | −2.9 | −2.0 | +1.0 | +0.5 |
  | 2.5k | +4.0 | +8.8 | +0.8 | +1.6 | −0.4 | −1.7 | +1.1 | +0.9 |
  | 3.15k | +4.6 | +4.5 | +0.2 | +2.6 | +2.8 | +0.6 | +1.1 | +1.1 |
  | 5k | +2.7 | −1.5 | −0.4 | −1.3 | 0.0 | −1.6 | +3.4 | +2.9 |
  | 6.3k | −0.1 | −1.6 | −1.2 | −1.0 | −0.5 | −3.6 | +1.5 | +4.6 |
  | 8k | −2.5 | −0.6 | −1.6 | −2.9 | −2.2 | −6.1 | −0.4 | +1.8 |
  | 12.5k | −1.7 | −5.6 | −6.1 | −4.1 | −4.7 | −2.8 | −0.3 | +0.1 |
  | 16k | −3.7 | −3.1 | −5.2 | −3.8 | −5.5 | −1.1 | −1.2 | −0.1 |

- **The damaged front film accounts for mic0 and mic1, not the rest.** mic2, mic5, mic6 and mic7 also lose 1 dB or less at 1 kHz. Only mic3 and mic4 lose 2–4 dB there. Every mic has a peak somewhere in 2.5–6 kHz and real cut only above about 12 kHz. So the film over the undamaged holes is not giving the predicted 6–14 dB either.

## Film + foam (2026-12-04)

Popfilter foam placed over the mics inside the test bed, film still on, flex refitted.

| Takes | Condition | Notes |
|---|---|---|
| 0047 | in `excluded/` | Named `FILM_FOAM_p1`, but it is an ambient take (user; levels match 0048 within 0.2 dB). Not used |
| 0048 | FILM_FOAM ambient | |
| 0049–0051 | FILM_FOAM P1/P2/P3, one take each | 14:06–14:08 |

- No clipping. Margin over ambient as before: 27–35 dB at 2–8 kHz, 16–31 dB at 8–16 kHz.
- **The foam adds almost nothing.** FOAM − FILM (mean of film fits 1 and 2), octave bands, mean of P1–P3, ambient-subtracted (dB):

  | Band | mic0 | mic1 | mic2 | mic3 | mic4 | mic5 | mic6 | mic7 |
  |---|---|---|---|---|---|---|---|---|
  | 1–2k | +0.1 | +0.3 | +0.3 | +1.1 | +0.8 | +0.9 | +0.8 | −0.2 |
  | 2–4k | +0.5 | +0.3 | +0.8 | +1.0 | +2.0 | +3.3 | +2.6 | +0.8 |
  | 4–8k | −0.4 | −2.2 | −0.5 | −1.4 | −1.4 | +0.4 | −0.3 | +1.7 |
  | 8–16k | −3.1 | −4.8 | −0.6 | +0.5 | −1.7 | 0.0 | +0.5 | +0.3 |

  Most of this is inside the film fit-to-fit spread (about ±1.2 dB, up to 3 dB on mic6). The only clear cut is mic0 and mic1 at 8–16 kHz (−3 to −5 dB).
- **Total, FOAM − BED** (film + foam against the bare holes), median over mics: −0.1 dB at 1–2k, **+3.5 dB at 2–4k**, −1.9 dB at 4–8k, −2.7 dB at 8–16k.
- **Why it differs from the tunnel-floor popfilter test** (more than 20 dB at 2–8 kHz at 60 mph, `reference/PORT_FILTER_PLAN.md`): open-cell foam is close to transparent to sound. What it blocks is the flow's own pressure fluctuations at the port. A speaker on the bench only tests the first. In the tunnel, watch whether the 4–8 kHz laminar/turbulent step survives the foam, since the transition signal is itself flow pressure fluctuation at the wall.

## Conclusion (experiment closed 2026-12-04)

The user ended the bench experiment here. The setup had too many non-idealities to say much more, and the wind-tunnel test of the foam method will be more informative.

What it did establish:
- **Per-mic sensitivity (bare flex):** mic1–mic7 within ±0.5 dB, mic0 about +1 dB. This is the solid result, usable as a per-mic correction.
- **Open holes (BED):** no measurable loss at 1–8 kHz. Most of the BED change is the block raising the mics above the floor.
- **Seating in this test bed is not repeatable:** about ±1 dB at 1–8 kHz between fits, and 3–5 dB on some mics at high frequency. The mics don't seat in the rough PETG pockets.
- **Monokote as applied:** about 0 to −1 dB at 1 kHz on most mics, resonance peaks of +2 to +9 dB at 2.5–6 kHz, and 3–7 dB of cut only above 12 kHz. Film damaged at the front (mic0/mic1), and likely slack elsewhere. Not the 6–14 dB flat attenuator the model predicted.
- **Foam over film:** no further cut at 1–8 kHz on the bench.

Not done: holes not measured, film fit 3, the film re-take a few hours later, the closing RAW check, and the tone fit check.

**Plots** (`plots/`, made by `tools/cal_bench_plots.py`, which needs numpy and matplotlib):
1. `1_bench_vs_tunnel_psd.png`: the bench noise is 25–36 dB below the 60 mph wing run above 1 kHz, and the phone adds nothing below about 400 Hz.
2. `2_mic_sensitivity.png`: per-mic sensitivity. mic0 is +1.0 / +0.9 / +0.7 dB (2–4k / 4–8k / 8–16k); mic1–mic7 are within ±0.6 dB.
3. `3_seating_spread.png`: fit-to-fit spread per mic and band, without film (3 fits) and with film (2 fits).
4. `4_film_foam_response.png`: film and film + foam against open holes, one panel per mic, with the seating spread and the model's predicted loss.

**Why the tunnel is needed:** besides the level gap, flow pressure at 60 mph travels at roughly 16–21 m/s along the wall. At 4–8 kHz that gives wavelengths of about 2–5 mm, the same size as the 1.6–2.4 mm holes. The port therefore averages flow pressure over the hole in a way it never does for sound (wavelength 4–9 cm at 4–8 kHz). Foam likewise acts on flow pressure, not sound. A speaker can't test either effect.

## Film checklist (as planned; superseded by the conclusion above)

Steps 1–3 were done on 2026-12-04 (takes 0034–0036 above).

1. ~~**Leave everything in place**~~ (done).
2. **Warm up the phone:** play the noise at max for about 5 minutes before the first take.
3. ~~**Link the two days**~~ (done).
4. **Measure the holes:** with the flex out (a bit poked into a hole with a mic under it can damage the mic's port), find the largest drill bit that slides into each hole without force and record it as that hole's actual D. Under film, loss depends strongly on D (roughly 1.5–2 dB per 0.1 mm on a 2 mm hole when the loss is large), so the analysis should use measured sizes, not nominal ones. If any hole gets reamed or cleaned, refit the flex and re-record the BED P1–P3 takes before ironing: the film must be compared against the same holes.
   While the holes are open, also look down each one from the top with a light. The mic's sound port should sit centred in the hole. This is the only view of the mics from the front, and the film will cover it.
   **Then mark the back.** With every mic centred, and before the backer goes in, draw a fine tick across the flex edge onto the block beside each mic, and photograph the back. After ironing, line up the ticks: that brings the front view round to the side you can see.
4b. **Try the tone fit check before ironing.** The recorder's calibration check (remote page: Run check / Save as baseline) has never been tested on the board. Play `source/tones_2k_6k3_9k_14k_48k_3min.wav` from the phone at P2 and set the page's tones to `2000, 6300, 9000, 14000`. Run a check, save it as the baseline, reseat the flex, and check again. If "vs others" turns amber or red on the mics that moved, it can serve as the seating check once the film hides the holes. 2 kHz is the control, since seating barely moves it. 6.3, 9 and 14 kHz are where mic5 and mic7 moved. Keep still during a check: a single tone is sensitive to reflections.
5. **Fit the film:** take the flex out, iron one Monokote sheet over the whole top (PETG: lowest setting that bonds, keep the iron moving), let it cool, and refit with the same gaskets. Seat the flex **the same way as the BED fits**: same backer and foam, pressed along its whole length, firmest at the mic5–mic7 end. If the method changes (more foam, shims), record two or three BED P2 fits with the new method before ironing, so both conditions share it.
6. **Film takes, fit 1:** `FILM_ambient`, then `FILM_p1/p2/p3`, r1 and r2.
   If the tone check worked in step 4b, run it on film fit 1 and save that as the new baseline.
7. **Fits 2 and 3:** pull the flex out, reseat it by the back marks, run the tone check, and reseat again until no mic is amber. Then record `FILM_fit2_p2_r1`/`_r2`. Repeat for `FILM_fit3`. Seating, not phone position, is now the biggest error, so repeated fits are worth more than extra positions. Film loss per mic = mean of the three FILM fits − mean of the three BED fits at P2, and the spread gives the error bar.
8. **A few hours later:** `FILM_p2_r1`/`_r2` again without touching anything, since the film's tension relaxes. Day 2 was a fresh fit, so there is no sign that seating drifts on its own; this take measures the film.
9. **Optional:** take the flex out and record `RAW_p2` twice on the floor, to check the mics haven't changed.
