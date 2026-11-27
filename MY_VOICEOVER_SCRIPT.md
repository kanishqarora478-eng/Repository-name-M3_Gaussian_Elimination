# Human Voice-Over Recording Script — Gaussian Elimination (M3)

- **Project:** Gaussian Elimination — How to Solve a 3×3 System of Linear Equations
- **Total Video Length:** ~4 minutes 18 seconds (`257.5 s`)
- **Total Narration Length:** ~4 minutes 14 seconds (`254.4 s`) across 6 scenes
- **Speaking Style:** Natural, confident, conversational — like explaining the topic clearly to a classmate. Speak at a steady, relaxed pace (around 145–155 words per minute) and respect the pause cues so your voice lines up smoothly with the on-screen Manim animations.

---

## Quick Recording Tips Before You Start

1. **Record One File Per Scene (Recommended):** Save 6 separate clips (`scene_1`, `scene_2`, `scene_3`, `scene_4`, `scene_5`, `scene_6` in `.wav`, `.m4a`, or `.mp3`). This makes timing each scene effortless when we swap your voice into the video.
2. **Keep Pauses Clean:** Leave ~0.5–1.0 second of quiet room silence at the start and end of each clip, and follow the `[pause]` markers inside each scene so the equations and matrix animations have time to play.
3. **Consistent Variable Naming:** Decide before recording whether you pronounce `z` as **"zee"** or **"zed"**, and keep it consistent across all six scenes.
4. **Natural Contractions Are Fine:** Where the original text says *"Let us"*, feel free to say **"Let's"** if that feels more natural in your own voice—the mathematical meaning stays identical.

### Pronunciation & Emphasis Guide

| Term | Pronunciation Guide | Delivery Note |
| :--- | :--- | :--- |
| **Gaussian** | *GOW-see-un* (rhymes with "cow-see-un") | Slight emphasis on the first syllable |
| **Echelon** | *ESH-uh-lon* | Crisp "esh", soft "uh-lon" |
| **Coefficient** | *koh-eh-FISH-unt* | Don't rush through the middle syllables |
| **Augmented** | *awg-MEN-tid* | Emphasize "MEN" |
| **Pivot** | *PIV-ut* | Clear short "i" |
| **3×3** | *three-by-three* | Pause briefly after saying it |
| **Negative 1** | *neg-uh-tiv one* | Say "negative one" (clearer than "minus one" when reading matrix entries) |
| **2x, 3y, 3z** | *two-ex, three-why, three-zee/zed* | Slight beat between terms in an equation |

---

## Scene 1: Hook / Real-World Context

- **Target Narration Duration:** **~35 seconds** *(Video clip: 35.7 s)*
- **Mood & Pacing:** Curious and engaging — you are setting up a puzzle for classmates.

### Cue `s1_01` *(0:00 – 0:07 | ~6.8 s)*
> Suppose we have three mystery lab components: `[short pause]` a processor **x**, a memory module **y**, and a storage drive **z**. `[pause 0.5s]`

### Cue `s1_02` *(0:07 – 0:18 | ~11.7 s)*
> Three bundles give us three equations: `[short pause]` **x** plus **y** plus **z** equals **6**, `[short pause]` **2x** plus **3y** plus **z** equals **11**, `[short pause]` and **x** plus **2y** plus **3z** equals **14**. `[pause 0.5s]`

### Cue `s1_03` *(0:18 – 0:24 | ~5.5 s)*
> So how can we find three unknown values `[short pause]` when we have three interconnected equations? `[pause 0.9s]`

*(Speaking note: Deliver this as a genuine question, then leave a full ~1 second pause while the question banner highlights the equations.)*

### Cue `s1_04` *(0:24 – 0:30 | ~6.4 s)*
> Solving them individually with substitution gets messy fast, `[short pause]` and for larger systems, guesswork breaks down. `[pause 0.5s]`

### Cue `s1_05` *(0:30 – 0:35 | ~4.9 s)*
> What we need is a clean, systematic algorithm: `[short pause]` **Gaussian Elimination** *(GOW-see-un ih-lim-uh-NAY-shun)*. `[pause 0.8s]`

---

## Scene 2: Concept Introduction

- **Target Narration Duration:** **~35 seconds** *(Video clip: 35.2 s)*
- **Mood & Pacing:** Clear and instructional — introducing the core vocabulary.

### Cue `s2_01` *(0:00 – 0:06 | ~5.7 s)*
> **Gaussian Elimination** is a structured algorithm for solving linear systems step by step. `[pause 0.5s]`

### Cue `s2_02` *(0:06 – 0:15 | ~9.0 s)*
> First, we pack the coefficients *(koh-eh-FISH-unts)* of **x**, **y**, and **z** into a **coefficient matrix**, `[short pause]` and append the constants behind a bar to form the **augmented matrix** *(awg-MEN-tid MAY-triks)*. `[pause 0.6s]`

### Cue `s2_03` *(0:15 – 0:22 | ~7.0 s)*
> Each row is an equation. `[short pause]` Our goal is **Row Echelon Form** *(row ESH-uh-lon form)* — a staircase where every leading **pivot** *(PIV-ut)* has zeros below it. `[pause 0.5s]`

### Cue `s2_04` *(0:22 – 0:30 | ~8.5 s)*
> We use three **elementary row operations**: `[short pause]` swapping two rows, `[short pause]` scaling a row by a non-zero constant, `[short pause]` and adding a multiple of one row to another. `[pause 0.6s]`

### Cue `s2_05` *(0:30 – 0:35 | ~4.6 s)*
> Because every move is **reversible**, `[short pause]` the solution set never changes. `[pause 0.8s]`

---

## Scene 3: Visual Intuition

- **Target Narration Duration:** **~35.5 seconds** *(Video clip: 36.0 s)*
- **Mood & Pacing:** Calm and visual — guide the viewer's eyes as each 3D plane appears.

### Cue `s3_01` *(0:00 – 0:06 | ~6.2 s)*
> Visually, each linear equation in **x**, **y**, and **z** defines a flat plane in **3D** *(three-DEE)* space. `[pause 0.5s]`

### Cue `s3_02` *(0:06 – 0:12 | ~5.4 s)*
> Equation one — **x** plus **y** plus **z** equals **6** — forms this **cyan** *(SY-an)* plane. `[pause 0.6s]`

### Cue `s3_03` *(0:12 – 0:20 | ~8.5 s)*
> Equation two — **2x** plus **3y** plus **z** equals **11** — adds a **blue** plane. `[short pause]` Together, they intersect along this straight line. `[pause 0.6s]`

### Cue `s3_04` *(0:20 – 0:29 | ~9.0 s)*
> Now equation three — **x** plus **2y** plus **3z** equals **14** — slices across that line `[short pause]` at one unique common intersection point. `[pause 0.6s]`

### Cue `s3_05` *(0:29 – 0:35 | ~6.4 s)*
> That point is our unique solution. `[short pause]` Let's encode these planes into an augmented matrix and solve it. `[pause 0.8s]`

*(Note: "Let us" or "Let's" both work well here.)*

---

## Scene 4: Worked Numerical Example

- **Target Narration Duration:** **~1 minute 38 seconds (`97.6 s`)** *(Video clip: 98.2 s)*
- **Mood & Pacing:** Patient, deliberate, and step-by-step — slow down slightly when reading row numbers so classmates can follow the arithmetic on screen.

### Cue `s4_01` *(0:00 – 0:11 | ~11.0 s)*
> First, we write our system as the **augmented matrix**: `[short pause]` **1, 1, 1, 6**; `[short pause]` **2, 3, 1, 11**; `[short pause]` and **1, 2, 3, 14**. `[pause 0.6s]`

*(Speaking note: Pause slightly between each row so the cadence sounds like grouping numbers cleanly.)*

### Cue `s4_02` *(0:11 – 0:18 | ~6.9 s)*
> **Step one**: our first **pivot** is **1** in row one, column one. `[short pause]` We must eliminate the **2** and the **1** directly below it. `[pause 0.5s]`

### Cue `s4_03` *(0:18 – 0:30 | ~11.8 s)*
> Apply: **row two** becomes **row two minus 2 times row one**. `[short pause]` Subtracting **2, 2, 2, 12** from **2, 3, 1, 11** `[short pause]` gives **0, 1, negative 1, and negative 1**. `[pause 0.6s]`

### Cue `s4_04` *(0:30 – 0:42 | ~12.7 s)*
> Next, **row three** becomes **row three minus row one**. `[short pause]` Subtracting **1, 1, 1, 6** from **1, 2, 3, 14** `[short pause]` leaves **0, 1, 2, and 8**. `[short pause]` Column one is cleared! `[pause 0.8s]`

### Cue `s4_05` *(0:42 – 0:49 | ~6.5 s)*
> **Step two**: move to the second **pivot**, **1** in row two, column two, `[short pause]` and target the **1** directly beneath it. `[pause 0.5s]`

### Cue `s4_06` *(0:49 – 1:01 | ~12.1 s)*
> Apply: **row three** becomes **row three minus row two**. `[short pause]` Careful with signs: **2** minus **negative 1** is **3**, `[short pause]` and **8** minus **negative 1** is **9**. `[short pause]` Row three becomes **0, 0, 3, 9**. `[pause 0.6s]`

*(Speaking note: Emphasize "negative 1" clearly so the sign flip from subtraction is easy to hear.)*

### Cue `s4_07` *(1:01 – 1:08 | ~6.9 s)*
> Notice the **pivot staircase** — **1, 1, and 3** — with zeros below. `[short pause]` That is **Row Echelon Form** *(row ESH-uh-lon form)*! `[pause 0.9s]`

### Cue `s4_08` *(1:08 – 1:16 | ~7.7 s)*
> **Step three** is **back substitution**, starting from the bottom. `[short pause]` Row three says **3z equals 9**, `[short pause]` so **z equals 3**. `[pause 0.5s]`

### Cue `s4_09` *(1:16 – 1:25 | ~9.0 s)*
> Row two says **y minus z equals negative 1**. `[short pause]` Substituting **z equals 3** gives **y minus 3 equals negative 1**, `[short pause]` so **y equals 2**. `[pause 0.5s]`

### Cue `s4_10` *(1:25 – 1:38 | ~13.0 s)*
> Finally, row one says **x plus y plus z equals 6**. `[short pause]` With **y equals 2** and **z equals 3**, `[short pause]` we get **x equals 1**. `[short pause]` Our solution is **x equals 1, y equals 2, z equals 3**. `[pause 1.0s]`

---

## Scene 5: Mathematical Interpretation

- **Target Narration Duration:** **~32 seconds** *(Video clip: 32.7 s)*
- **Mood & Pacing:** Upbeat and reassuring — confirming everything checks out algebraically and geometrically.

### Cue `s5_01` *(0:00 – 0:06 | ~6.2 s)*
> Let's verify **x equals 1, y equals 2, and z equals 3** in the original equations. `[pause 0.5s]`

### Cue `s5_02` *(0:06 – 0:19 | ~13.0 s)*
> **1** plus **2** plus **3** equals **6**. `[short pause]` **2 times 1** plus **3 times 2** plus **3** equals **11**. `[short pause]` And **1** plus **2 times 2** plus **3 times 3** equals **14**. `[short pause]` All three hold! `[pause 0.7s]`

### Cue `s5_03` *(0:19 – 0:25 | ~5.6 s)*
> In **3D** space, **1, 2, 3** is the exact point where all three planes meet. `[pause 0.5s]`

### Cue `s5_04` *(0:25 – 0:32 | ~7.4 s)*
> Gaussian Elimination simply transformed the system into easier **echelon** *(ESH-uh-lon)* planes `[short pause]` without changing that intersection point. `[pause 0.8s]`

---

## Scene 6: Summary and Credits

- **Target Narration Duration:** **~19 seconds** *(Video clip: 19.7 s)*
- **Mood & Pacing:** Confident wrap-up and warm sign-off.

### Cue `s6_01` *(0:00 – 0:05 | ~5.4 s)*
> Three key takeaways: `[short pause]` first, convert any linear system into an **augmented matrix**. `[pause 0.5s]`

### Cue `s6_02` *(0:05 – 0:14 | ~8.8 s)*
> Second, **elementary row operations** reach **Row Echelon Form** while preserving solutions. `[short pause]` Third, **back substitution** reveals every unknown. `[pause 0.7s]`

### Cue `s6_03` *(0:14 – 0:19 | ~4.9 s)*
> Thanks for watching, and good luck with **Linear Algebra and Calculus**! `[pause 1.2s]`

---

## Summary Table of Target Durations

| Scene | Title | Current Audio Duration | Rendered Video Duration |
| :--- | :--- | :---: | :---: |
| Scene 1 | Hook / Real-World Context | `35.2 s` | `35.7 s` |
| Scene 2 | Concept Introduction | `34.7 s` | `35.2 s` |
| Scene 3 | Visual Intuition (3D Planes) | `35.5 s` | `36.0 s` |
| Scene 4 | Worked Numerical Example | `97.6 s` | `98.2 s` |
| Scene 5 | Mathematical Interpretation | `32.2 s` | `32.7 s` |
| Scene 6 | Summary and Credits | `19.1 s` | `19.7 s` |
| **Total** | **Full Video** | **`254.4 s` (~4m 14s)** | **`257.5 s` (~4m 18s)** |

## Next Step (Once You Finish Recording)

When you have recorded your audio files (ideally one file per scene, e.g. `scene_1.wav` through `scene_6.wav`, or `.m4a`/`.mp3`), drop them into the project or let me know where they are saved. I will then normalize and sync your recordings to the existing rendered scenes without touching the animations unless timing adjustments are needed.
