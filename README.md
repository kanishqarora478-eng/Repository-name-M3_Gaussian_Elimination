# Gaussian Elimination — 3×3 System of Linear Equations

> **M3 Linear Algebra and Calculus — Internal Assessment Project**  
> Recommended GitHub Repository Name: `M3_AnimationVideo_Concept_StudentID`

## Project Overview

This repository contains a complete, reproducible mathematical animation video project explaining **Gaussian Elimination for a 3×3 System of Linear Equations**, built using **Manim Community Edition**, **NumPy**, **FFmpeg**, and **ReportLab**.

Rather than a static slideshow, the video teaches Gaussian elimination through animated matrix transformations, glowing pivot highlights, curved row-operation arrows, accurate 3D plane geometry, algebraic verification, and synchronized student-recorded English voice-over narration.

- **Final Submitted Video:** [`Gaussian_Elimination_Final_My_Voice.mp4`](Gaussian_Elimination_Final_My_Voice.mp4) (`1920×1080`, `16:9` Landscape, `60 FPS`, MP4 with AAC audio, `258.54 s` / `4.31 min`)
- **Human Voice-Over Source:** Student-recorded narration (`Assets/my_voiceover/scene_1.m4a`–`scene_6.m4a`, total `242.90 s`)
- **Initial Prototype Backup:** [`Gaussian_Elimination_Video.mp4`](Gaussian_Elimination_Video.mp4) and `Assets/audio/` (retained only as early TTS timing reference backups; no AI-generated speech appears in the final video)
- **Student:** Kanishq Arora
- **Student ID:** `[INSERT STUDENT ID]`
- **Subject:** Linear Algebra and Calculus (M3)

---

## Learning Objectives

By the end of this video, students should be able to:
1. Understand how Gaussian elimination systematically solves linear systems.
2. Represent a 3×3 system of linear equations using an **augmented matrix** `[A | b]`.
3. Perform the three **elementary row operations** while preserving the solution set.
4. Obtain **Row Echelon Form (REF)** and identify **pivot elements**.
5. Determine and verify the unique solution using **back substitution** and **3D plane intersection**.

---

## Topic & Worked Example Summary

We solve the 3×3 linear system:

```text
  x +  y +  z =  6
 2x + 3y +  z = 11
  x + 2y + 3z = 14
```

1. **Augmented Matrix:**
   ```text
   [ 1  1  1 |  6 ]
   [ 2  3  1 | 11 ]
   [ 1  2  3 | 14 ]
   ```
2. **Forward Elimination (Step 1 — Column 1):**
   - `R2 -> R2 - 2R1` → `[ 0  1 -1 | -1 ]`
   - `R3 -> R3 - R1` → `[ 0  1  2 |  8 ]`
3. **Forward Elimination (Step 2 — Column 2):**
   - `R3 -> R3 - R2` → `[ 0  0  3 |  9 ]` (Row Echelon Form achieved!)
4. **Back Substitution (Step 3):**
   - `3z = 9  =>  z = 3`
   - `y - z = -1  =>  y = 2`
   - `x + y + z = 6  =>  x = 1`
5. **Unique Solution:** `(x, y, z) = (1, 2, 3)`

---

## Technology Stack & Audio Workflow

- **Python 3.12+**
- **Manim Community Edition** — Mathematical animations & 3D plane visualization
- **NumPy** — Independent numerical & geometric verification
- **FFmpeg** — Audio normalization, scene synchronization, muxing, and 1080p60 H.264/AAC export
- **LaTeX (`latex` + `dvisvgm`)** — Crisp typesetting of equations and matrices
- **Student Human Voice-Over (`Assets/my_voiceover/*.m4a`)** — Recorded by Kanishq Arora for all six scenes (`MY_VOICEOVER_SCRIPT.md`), processed via `Code/replace_voiceover.py` using a `70 Hz` high-pass filter and two-pass linear loudness normalization (`-15.5 LUFS` target, `linear=true`) without altering speaking speed or pitch
- **Initial TTS Timing Reference (`Code/generate_audio.py`)** — Used only during initial animation pacing and prototyping; all six AI-generated reference voice tracks were completely replaced by Kanishq Arora's own recorded human voice in the final submitted video
- **ReportLab** — Automated generation of academic PDF documentation

---

## Installation Instructions

1. **System Prerequisites (macOS with Homebrew):**
   ```bash
   brew install ffmpeg cairo pango pkg-config
   ```
   Ensure a TeX distribution (`latex` and `dvisvgm`, e.g. MacTeX / BasicTeX / TinyTeX) is available on your `PATH`.

2. **Python Environment:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r Code/requirements.txt
   ```

---

## Rendering & Voice-Over Sync Instructions

1. **Synchronize the student-recorded human voice-over (`Assets/my_voiceover/*.m4a`) with the rendered 1080p60 scenes:**
   ```bash
   cd Code
   python replace_voiceover.py
   ```
   This normalizes the six `.m4a` recordings consistently, adds a brief hold before Scene 1's fade-out so no words are clipped, preserves trailing silence in Scenes 2–6, and exports `Gaussian_Elimination_Final_My_Voice.mp4` along with `Assets/my_voiceover_clips/voiceover_sync_report.json`.

2. **Re-render the Manim scenes from scratch (if needed):**
   ```bash
   cd Code
   python main.py --quality high --render-only
   python replace_voiceover.py
   ```
   For a quick low-resolution Manim preview (`480p15`):
   ```bash
   cd Code
   python main.py --quality low --render-only
   ```

3. **Regenerate the numerical verification report and supporting PDFs in `Documentation/`:**
   ```bash
   cd Code
   python math_verify.py
   python generate_docs.py
   ```

4. **Render an individual scene directly with Manim:**
   ```bash
   cd Code
   manim -pqh scene_4_worked_example.py Scene4WorkedExample
   ```

---

## Project Structure

```text
M3_Gaussian_Elimination/
│
├── README.md
├── MY_VOICEOVER_SCRIPT.md
├── Gaussian_Elimination_Final_My_Voice.mp4
├── Gaussian_Elimination_Video.mp4          (initial TTS prototype backup)
│
├── Code/
│   ├── main.py
│   ├── common.py
│   ├── math_verify.py
│   ├── narration_data.py
│   ├── generate_audio.py                   (initial TTS timing reference tool)
│   ├── replace_voiceover.py                (final human voiceover sync & export)
│   ├── generate_docs.py
│   ├── scene_1_hook.py
│   ├── scene_2_concept.py
│   ├── scene_3_visualisation.py
│   ├── scene_4_worked_example.py
│   ├── scene_5_interpretation.py
│   ├── scene_6_credits.py
│   └── requirements.txt
│
├── Documentation/
│   ├── Storyboard.pdf
│   ├── Narration_Script.pdf
│   ├── Mathematical_Verification.pdf
│   └── References_and_AI_Disclosure.pdf
│
└── Assets/
    ├── my_voiceover/                       (student human voice recordings: scene_1..6.m4a)
    ├── my_voiceover_clips/                 (normalized clips & voiceover_sync_report.json)
    ├── audio/                              (initial TTS reference audio & timings.json backup)
    └── verification_report.json
```

---

## References

- Gilbert Strang, *Introduction to Linear Algebra* (5th ed.), Wellesley-Cambridge Press, 2016.
- Howard Anton & Chris Rorres, *Elementary Linear Algebra* (11th ed.), Wiley, 2014.
- Erwin Kreyszig, *Advanced Engineering Mathematics* (10th ed.), Wiley.
- Manim Community Edition Documentation: https://docs.manim.community
- NumPy Documentation: https://numpy.org
- FFmpeg Documentation: https://ffmpeg.org

---

## AI Tool Disclosure

AI assistance (Antigravity / Gemini coding assistant) was used during project development for:
- Scaffolding Python/Manim Community Edition animation scripts across the six storyboard scenes.
- Drafting and structuring the conversational educational narration script (`MY_VOICEOVER_SCRIPT.md`).
- Generating initial text-to-speech (TTS) reference audio during early prototyping to establish scene pacing and baseline timings.
- Automating the generation of supporting PDF documentation via ReportLab.

**Human Voice-Over & Verification:** All six initial AI-generated voice tracks were completely replaced by Kanishq Arora's own recorded human voice (`Assets/my_voiceover/scene_1.m4a`–`scene_6.m4a`) in the final submitted video (`Gaussian_Elimination_Final_My_Voice.mp4`). No AI-generated speech appears in the final submitted video. All mathematical formulations, matrix entries, elementary row operations, pivot selections, back-substitution steps, and 3D plane equations were independently verified using NumPy (`Code/math_verify.py`). No external copyrighted video clips or lecture audio were used.
