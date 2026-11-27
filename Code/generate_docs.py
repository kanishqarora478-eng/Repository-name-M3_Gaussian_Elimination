"""
Generates all four academic PDF documents in Documentation/ using ReportLab:
1. Storyboard.pdf
2. Narration_Script.pdf
3. Mathematical_Verification.pdf
4. References_and_AI_Disclosure.pdf

Uses Assets/my_voiceover_clips/voiceover_sync_report.json as the authoritative
record of the final human-voiced video and scene durations, Assets/audio/timings.json
only for initial AI reference cue pacing, and Assets/verification_report.json for
numerical verification data.
"""

import json
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

ROOT = Path(__file__).resolve().parent.parent
DOC_DIR = ROOT / "Documentation"
SYNC_REPORT_JSON = ROOT / "Assets" / "my_voiceover_clips" / "voiceover_sync_report.json"
AUDIO_TIMINGS = ROOT / "Assets" / "audio" / "timings.json"
VERIFY_JSON = ROOT / "Assets" / "verification_report.json"

NAVY = colors.HexColor("#0B1020")
CYAN = colors.HexColor("#0891B2")
BLUE = colors.HexColor("#2563EB")
SLATE = colors.HexColor("#334155")
LIGHT_BG = colors.HexColor("#F1F5F9")
BORDER = colors.HexColor("#CBD5E1")
MINT = colors.HexColor("#059669")


def build_styles():
    base = getSampleStyleSheet()
    return {
        "title": ParagraphStyle(
            "TitleCustom",
            parent=base["Title"],
            fontName="Helvetica-Bold",
            fontSize=20,
            leading=24,
            textColor=NAVY,
            spaceAfter=6,
        ),
        "subtitle": ParagraphStyle(
            "SubCustom",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=10.5,
            leading=14,
            textColor=SLATE,
            spaceAfter=14,
        ),
        "h2": ParagraphStyle(
            "H2Custom",
            parent=base["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=13,
            leading=17,
            textColor=BLUE,
            spaceBefore=12,
            spaceAfter=5,
        ),
        "body": ParagraphStyle(
            "BodyCustom",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=10,
            leading=14,
            textColor=colors.HexColor("#1E293B"),
            spaceAfter=6,
        ),
        "mono": ParagraphStyle(
            "MonoCustom",
            parent=base["Code"],
            fontName="Courier",
            fontSize=9.2,
            leading=13,
            textColor=NAVY,
            backColor=LIGHT_BG,
            borderPadding=6,
            spaceAfter=8,
        ),
        "cell": ParagraphStyle(
            "CellCustom",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=9,
            leading=12.5,
            textColor=colors.HexColor("#1E293B"),
        ),
        "cell_bold": ParagraphStyle(
            "CellBoldCustom",
            parent=base["Normal"],
            fontName="Helvetica-Bold",
            fontSize=9,
            leading=12.5,
            textColor=NAVY,
        ),
    }


def make_header_block(styles, doc_title: str, subtitle: str):
    return [
        Paragraph(doc_title, styles["title"]),
        Paragraph(
            f"{subtitle}<br/>"
            "<b>Course:</b> Linear Algebra and Calculus (M3) &nbsp;|&nbsp; "
            "<b>Student:</b> Kanishq Arora &nbsp;|&nbsp; "
            "<b>Student ID:</b> [INSERT STUDENT ID]",
            styles["subtitle"],
        ),
    ]


def fmt_time(sec: float) -> str:
    m = int(sec // 60)
    s = sec - m * 60
    return f"{m:02d}:{s:05.2f}"


def scene_sync_map(sync_report: dict) -> dict:
    return {sc["scene"]: sc for sc in sync_report.get("scenes", [])}


def generate_storyboard(styles, sync_report: dict):
    doc = SimpleDocTemplate(
        str(DOC_DIR / "Storyboard.pdf"),
        pagesize=A4,
        leftMargin=1.8 * cm,
        rightMargin=1.8 * cm,
        topMargin=1.8 * cm,
        bottomMargin=1.8 * cm,
    )
    specs = sync_report.get("final_specs", {})
    total_vid = specs.get("duration_s", 0.0)
    total_voice = sum(sc.get("voice_duration_s", 0.0) for sc in sync_report.get("scenes", []))
    sync_by_scene = scene_sync_map(sync_report)

    story = make_header_block(
        styles,
        "Video Storyboard: Gaussian Elimination (3x3 Systems)",
        (
            f"Six-Scene Educational Animation Plan (1920x1080, 16:9, 60 FPS, Manim Community Edition)<br/>"
            f"<b>Final Video:</b> Gaussian_Elimination_Final_My_Voice.mp4 "
            f"({total_vid:.2f}s / {total_vid / 60:.2f} min) &nbsp;|&nbsp; "
            f"<b>Human Narration:</b> {total_voice:.2f}s"
        ),
    )

    scenes_meta = [
        (
            "scene_1",
            "Scene 1: Hook / Real-World Context",
            "Motivate the need for a systematic method using a relatable three-unknown bundle puzzle.",
            "Dark navy workspace with three color-coded component cards (x in cyan, y in blue, z in yellow) transforming into three simultaneous equations. An ad-hoc substitution panel shows tangled expressions before introducing Gaussian Elimination. Includes a brief 0.995s pre-fadeout hold so the full human narration completes cleanly.",
            "System: x + y + z = 6; 2x + 3y + z = 11; x + 2y + 3z = 14. Key prompt: How can we find three unknowns from three interconnected equations?",
            "Introduces the 3-bundle puzzle, explains why manual substitution fails to scale, and introduces Gaussian Elimination.",
            "Transitions from the 'GAUSSIAN ELIMINATION' hero card to matrix notation in Scene 2.",
        ),
        (
            "scene_2",
            "Scene 2: Concept Introduction",
            "Introduce matrix representation, Row Echelon Form, pivot elements, and the three elementary row operations.",
            "Side-by-side transformation of the 3 equations into Coefficient Matrix A and Augmented Matrix [A | b] with column headers. Displays Row Echelon Form staircase and three visual cards for elementary row operations.",
            "Coefficient matrix A (3x3), Augmented matrix [A | b] (3x4), Row Echelon Form, pivots, and operations: R_i <-> R_j, R_i -> k R_i (k != 0), R_i -> R_i + k R_j.",
            "Explains how stripping variables into a matrix organizes equations and why reversible row operations preserve the solution set.",
            "Transitions from the solution-preservation theorem to 3D geometric intuition in Scene 3.",
        ),
        (
            "scene_3",
            "Scene 3: Visual Intuition",
            "Connect algebraic equations to three intersecting planes in 3D space.",
            "3D coordinate axes with Plane 1 (cyan), Plane 2 (blue), their white intersection line, and Plane 3 (yellow) meeting at a glowing golden sphere. Smooth camera orbit plus fixed-in-frame HUD bridging to the augmented matrix.",
            "Exact planes x+y+z=6, 2x+3y+z=11, x+2y+3z=14 parameterized cleanly around unique solution (1, 2, 3); det(A) = 3 != 0.",
            "Walks classmates through each plane appearing one by one, the pairwise intersection line, and the unique common intersection point.",
            "Previews the initial augmented matrix in the HUD and transitions to the step-by-step solve in Scene 4.",
        ),
        (
            "scene_4",
            "Scene 4: Worked Numerical Example",
            "Demonstrate every elimination step, pivot highlight, row arithmetic, Row Echelon Form, and back substitution.",
            "Persistent 3x4 AugmentedMatrix on the left with glowing gold pivot highlights, coral target boxes, curved row-operation arrows, and step-by-step arithmetic scratchpad on the right. In-place ReplacementTransform updates every row entry smoothly.",
            "M0 -> (R2 -> R2 - 2R1, R3 -> R3 - R1) -> M1 -> (R3 -> R3 - R2) -> M2 REF [[1,1,1|6],[0,1,-1|-1],[0,0,3|9]]. Back substitution: 3z=9 => z=3; y-z=-1 => y=2; x+y+z=6 => x=1.",
            "Conversational walkthrough explaining each pivot, target entry, sign check during subtraction, staircase check, and upward back substitution.",
            "Transitions from the highlighted solution box (x=1, y=2, z=3) to verification in Scene 5.",
        ),
        (
            "scene_5",
            "Scene 5: Mathematical Interpretation",
            "Verify the solution algebraically and show geometrically that Row Echelon Form preserves the intersection.",
            "Displays original equations with animated substitution and green checkmarks, then returns to 3D space and smoothly transforms the original planes into equivalent REF planes (y - z = -1 and z = 3) intersecting at (1, 2, 3).",
            "Verification: 1+2+3=6; 2(1)+3(2)+3=11; 1+2(2)+3(3)=14. Equivalent REF planes share unique intersection (1, 2, 3).",
            "Confirms every equation is satisfied and emphasizes that Gaussian Elimination simplifies geometry without moving the solution.",
            "Fades out 3D scene into the final summary and credits in Scene 6.",
        ),
        (
            "scene_6",
            "Scene 6: Summary and Credits",
            "Consolidate the three core learning takeaways and present full academic attribution.",
            "Three numbered takeaway cards (Augmented Matrix, Elementary Row Operations, Back Substitution) followed by a structured dark-navy closing frame with project metadata, references, and AI tool disclosure.",
            "Core workflow summary: System -> [A | b] -> Row Echelon Form -> Back Substitution -> Unique Solution.",
            "Recaps the three main takeaways clearly and thanks fellow M3 students.",
            "Fades cleanly to end of video.",
        ),
    ]

    for key, title, purpose, visual, math_content, narr_sum, transition in scenes_meta:
        sc = sync_by_scene.get(key, {})
        vid_dur = sc.get("final_scene_duration_s", 0.0)
        voice_dur = sc.get("voice_duration_s", 0.0)
        win_start = sc.get("timeline_start_s", 0.0)
        win_end = sc.get("timeline_end_s", 0.0)

        story.append(
            Paragraph(
                f"{title} &nbsp; <font color='#0891B2'>[{vid_dur:.2f}s video | {voice_dur:.2f}s voice]</font>",
                styles["h2"],
            )
        )
        rows = [
            [Paragraph("Purpose", styles["cell_bold"]), Paragraph(purpose, styles["cell"])],
            [
                Paragraph("Final Scene Timing", styles["cell_bold"]),
                Paragraph(
                    f"Video Duration: {vid_dur:.2f}s (Timeline {fmt_time(win_start)} - {fmt_time(win_end)}) | "
                    f"Human Voice-Over: {voice_dur:.2f}s",
                    styles["cell"],
                ),
            ],
            [Paragraph("Visual Description", styles["cell_bold"]), Paragraph(visual, styles["cell"])],
            [Paragraph("Mathematical Content", styles["cell_bold"]), Paragraph(math_content, styles["cell"])],
            [Paragraph("Narration Summary", styles["cell_bold"]), Paragraph(narr_sum, styles["cell"])],
            [Paragraph("Transition", styles["cell_bold"]), Paragraph(transition, styles["cell"])],
        ]
        tbl = Table(rows, colWidths=[4.0 * cm, 13.4 * cm])
        tbl.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (0, -1), LIGHT_BG),
                    ("GRID", (0, 0), (-1, -1), 0.6, BORDER),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("PADDING", (0, 0), (-1, -1), 6),
                ]
            )
        )
        story.append(tbl)
        story.append(Spacer(1, 8))

    doc.build(story)


def generate_narration_pdf(styles, sync_report: dict, ref_timings: dict):
    doc = SimpleDocTemplate(
        str(DOC_DIR / "Narration_Script.pdf"),
        pagesize=A4,
        leftMargin=1.8 * cm,
        rightMargin=1.8 * cm,
        topMargin=1.8 * cm,
        bottomMargin=1.8 * cm,
    )
    specs = sync_report.get("final_specs", {})
    final_video_dur = specs.get("duration_s", 0.0)
    total_human_voice = sum(sc.get("voice_duration_s", 0.0) for sc in sync_report.get("scenes", []))
    ref_total = ref_timings.get("_total_duration", 0.0)
    sync_by_scene = scene_sync_map(sync_report)

    story = make_header_block(
        styles,
        "Synchronized Narration Script",
        (
            "<b>Final Voice-Over:</b> Student-Recorded Human Voice (Kanishq Arora, Assets/my_voiceover/*.m4a)<br/>"
            f"<b>Final Video Duration:</b> {final_video_dur:.2f}s ({final_video_dur / 60:.2f} min) &nbsp;|&nbsp; "
            f"<b>Final Human Narration Duration:</b> {total_human_voice:.2f}s ({total_human_voice / 60:.2f} min)<br/>"
            f"<b>Initial AI Prototype Reference Duration:</b> {ref_total:.2f}s (used only for early pacing; replaced in final video)"
        ),
    )

    story.append(Paragraph("Final Human Voice-Over Synchronization Summary", styles["h2"]))
    summary_rows = [
        [
            Paragraph("Scene", styles["cell_bold"]),
            Paragraph("Final Video Window", styles["cell_bold"]),
            Paragraph("Final Video", styles["cell_bold"]),
            Paragraph("Human Voice", styles["cell_bold"]),
            Paragraph("Hold / Trailing Silence", styles["cell_bold"]),
            Paragraph("Initial AI Ref.", styles["cell_bold"]),
        ]
    ]
    for sc in sync_report.get("scenes", []):
        key = sc["scene"]
        ref_dur = ref_timings.get(key, {}).get("duration", 0.0)
        hold_str = f"+{sc['hold_added_s']:.2f}s hold, " if sc["hold_added_s"] > 0 else ""
        summary_rows.append(
            [
                Paragraph(key.replace("_", " ").title(), styles["cell_bold"]),
                Paragraph(f"{fmt_time(sc['timeline_start_s'])} - {fmt_time(sc['timeline_end_s'])}", styles["cell"]),
                Paragraph(f"{sc['final_scene_duration_s']:.2f}s", styles["cell"]),
                Paragraph(f"{sc['voice_duration_s']:.2f}s", styles["cell"]),
                Paragraph(f"{hold_str}{sc['trailing_silence_s']:.2f}s tail", styles["cell"]),
                Paragraph(f"{ref_dur:.2f}s", styles["cell"]),
            ]
        )

    sum_tbl = Table(summary_rows, colWidths=[2.3 * cm, 3.3 * cm, 2.3 * cm, 2.4 * cm, 4.3 * cm, 2.8 * cm])
    sum_tbl.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), LIGHT_BG),
                ("GRID", (0, 0), (-1, -1), 0.6, BORDER),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("PADDING", (0, 0), (-1, -1), 5),
            ]
        )
    )
    story.append(sum_tbl)
    story.append(Spacer(1, 6))
    story.append(
        Paragraph(
            "<i>Note on Timestamps:</i> Scene windows below reflect the exact rendered final video "
            "(<i>Gaussian_Elimination_Final_My_Voice.mp4</i>). Individual cue sub-ranges inside each scene table "
            "show the original animation beat cue reference timings from <i>Assets/audio/timings.json</i>; "
            "final spoken delivery follows Kanishq Arora's continuous human recording per scene.",
            styles["body"],
        )
    )

    scene_names = {
        "scene_1": "Scene 1: Hook / Real-World Context",
        "scene_2": "Scene 2: Concept Introduction",
        "scene_3": "Scene 3: Visual Intuition",
        "scene_4": "Scene 4: Worked Numerical Example",
        "scene_5": "Scene 5: Mathematical Interpretation",
        "scene_6": "Scene 6: Summary and Credits",
    }

    for key, label in scene_names.items():
        sc_sync = sync_by_scene.get(key, {})
        win_start = sc_sync.get("timeline_start_s", 0.0)
        win_end = sc_sync.get("timeline_end_s", 0.0)
        voice_dur = sc_sync.get("voice_duration_s", 0.0)
        ref_sc = ref_timings.get(key, {})

        story.append(
            Paragraph(
                f"{label} &nbsp; <font color='#0891B2'>({fmt_time(win_start)} - {fmt_time(win_end)} | "
                f"Human Voice: {voice_dur:.2f}s)</font>",
                styles["h2"],
            )
        )
        rows = [
            [
                Paragraph("Ref. Cue Window", styles["cell_bold"]),
                Paragraph("Cue", styles["cell_bold"]),
                Paragraph("Spoken Narration Script", styles["cell_bold"]),
            ]
        ]
        for seg in ref_sc.get("segments", []):
            abs_start = win_start + seg["start"]
            abs_end = win_start + seg["end"]
            rows.append(
                [
                    Paragraph(f"{fmt_time(abs_start)}<br/>to {fmt_time(abs_end)}", styles["cell"]),
                    Paragraph(seg["id"], styles["cell_bold"]),
                    Paragraph(seg["text"], styles["cell"]),
                ]
            )
        tbl = Table(rows, colWidths=[2.9 * cm, 1.7 * cm, 12.8 * cm])
        tbl.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, 0), LIGHT_BG),
                    ("GRID", (0, 0), (-1, -1), 0.6, BORDER),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("PADDING", (0, 0), (-1, -1), 5),
                ]
            )
        )
        story.append(tbl)
        story.append(Spacer(1, 8))

    doc.build(story)


def generate_math_verification_pdf(styles, vdata):
    doc = SimpleDocTemplate(
        str(DOC_DIR / "Mathematical_Verification.pdf"),
        pagesize=A4,
        leftMargin=1.8 * cm,
        rightMargin=1.8 * cm,
        topMargin=1.8 * cm,
        bottomMargin=1.8 * cm,
    )
    story = make_header_block(
        styles,
        "Mathematical & Numerical Verification Report",
        "Independent Verification via Python & NumPy (Code/math_verify.py)",
    )

    story.append(Paragraph("1. System of Linear Equations", styles["h2"]))
    story.append(
        Paragraph(
            "x + y + z = 6<br/>"
            "2x + 3y + z = 11<br/>"
            "x + 2y + 3z = 14",
            styles["mono"],
        )
    )

    story.append(Paragraph("2. Matrix Properties & Existence of Unique Solution", styles["h2"]))
    props = [
        ["Metric", "Computed Value", "Interpretation"],
        ["Determinant det(A)", str(vdata["determinant"]), "Non-zero => A is invertible; unique solution exists"],
        ["Rank(A)", str(vdata["rank_A"]), "Full column rank (3 = number of unknowns)"],
        ["Rank([A | b])", str(vdata["rank_augmented"]), "Rank(A) = Rank([A | b]) = 3 => Consistent & unique"],
        ["Condition Number", str(vdata["condition_number"]), "Well-conditioned linear system"],
        ["Pivots (REF)", str(vdata["pivots"]), "Three non-zero diagonal pivots (1, 1, 3)"],
    ]
    tbl = Table(props, colWidths=[4.2 * cm, 3.6 * cm, 9.6 * cm])
    tbl.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), LIGHT_BG),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 9),
                ("GRID", (0, 0), (-1, -1), 0.6, BORDER),
                ("PADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )
    story.append(tbl)

    story.append(Paragraph("3. Step-by-Step Elementary Row Operations", styles["h2"]))
    story.append(
        Paragraph(
            "Initial Augmented Matrix M0:<br/>"
            "[ 1   1   1 |  6 ]<br/>"
            "[ 2   3   1 | 11 ]<br/>"
            "[ 1   2   3 | 14 ]<br/><br/>"
            "Step 1a: R2 -> R2 - 2*R1 = [2-2, 3-2, 1-2 | 11-12] = [0, 1, -1 | -1]<br/>"
            "Step 1b: R3 -> R3 - R1   = [1-1, 2-1, 3-1 | 14-6]  = [0, 1,  2 |  8]<br/>"
            "Intermediate Matrix M1:<br/>"
            "[ 1   1   1 |  6 ]<br/>"
            "[ 0   1  -1 | -1 ]<br/>"
            "[ 0   1   2 |  8 ]<br/><br/>"
            "Step 2: R3 -> R3 - R2 = [0-0, 1-1, 2-(-1) | 8-(-1)] = [0, 0, 3 | 9]<br/>"
            "Row Echelon Form M2:<br/>"
            "[ 1   1   1 |  6 ]<br/>"
            "[ 0   1  -1 | -1 ]<br/>"
            "[ 0   0   3 |  9 ]",
            styles["mono"],
        )
    )

    story.append(Paragraph("4. Back Substitution & Residual Check", styles["h2"]))
    story.append(
        Paragraph(
            "From Row 3: 3z = 9  =>  z = 3<br/>"
            "From Row 2: y - z = -1  =>  y - 3 = -1  =>  y = 2<br/>"
            "From Row 1: x + y + z = 6  =>  x + 2 + 3 = 6  =>  x = 1<br/><br/>"
            f"NumPy np.linalg.solve(A, b) = {vdata['numpy_solve']}<br/>"
            f"Max Absolute Residual ||Ax - b||_inf = {vdata['residual_max_abs']}<br/>"
            f"Max REF Residual ||A_ref x - b_ref||_inf = {vdata['residual_ref_max_abs']}<br/>"
            "Substitution Check: 1+2+3=6 (OK); 2(1)+3(2)+3=11 (OK); 1+2(2)+3(3)=14 (OK).",
            styles["mono"],
        )
    )

    story.append(Paragraph("5. 3D Plane Geometry Verification", styles["h2"]))
    story.append(
        Paragraph(
            "In Scene 3 and Scene 5, each plane is parameterized directly around p0 = (1, 2, 3) using two orthonormal "
            "tangent vectors perpendicular to its exact normal vector n_i: P1 normal (1,1,1), P2 normal (2,3,1), P3 normal (1,2,3). "
            "Pairwise intersection direction between P1 and P2 is n1 x n2 = (-2, 1, 1), verified to satisfy both plane equations "
            "along the entire rendered line segment.",
            styles["body"],
        )
    )

    doc.build(story)


def generate_references_pdf(styles):
    doc = SimpleDocTemplate(
        str(DOC_DIR / "References_and_AI_Disclosure.pdf"),
        pagesize=A4,
        leftMargin=1.8 * cm,
        rightMargin=1.8 * cm,
        topMargin=1.8 * cm,
        bottomMargin=1.8 * cm,
    )
    story = make_header_block(
        styles,
        "References & AI Tool Disclosure",
        "Academic Integrity Statement for M3 Internal Assessment",
    )

    story.append(Paragraph("1. Academic & Technical References", styles["h2"]))
    refs = [
        "1. Gilbert Strang, <i>Introduction to Linear Algebra</i>, 5th Edition, Wellesley-Cambridge Press, 2016.",
        "2. Howard Anton & Chris Rorres, <i>Elementary Linear Algebra</i>, 11th Edition, Wiley, 2014.",
        "3. Erwin Kreyszig, <i>Advanced Engineering Mathematics</i>, 10th Edition, Wiley (Chapter 7: Linear Algebra).",
        "4. Manim Community Developers, <i>Manim Community Edition Documentation</i> (https://docs.manim.community).",
        "5. Charles R. Harris et al., <i>Array programming with NumPy</i>, Nature 585, 357-362 (2020).",
        "6. FFmpeg Project, <i>FFmpeg Multimedia Framework</i> (https://ffmpeg.org).",
    ]
    for r in refs:
        story.append(Paragraph(r, styles["body"]))

    story.append(Paragraph("2. AI Tool Disclosure", styles["h2"]))
    story.append(
        Paragraph(
            "In accordance with academic integrity guidelines, AI assistance (Antigravity / Gemini coding assistant) "
            "was utilized during the development of this project for:",
            styles["body"],
        )
    )
    bullets = [
        "• Structuring and scaffolding Python/Manim Community Edition animation scripts for the six storyboard scenes.",
        "• Drafting and organizing the conversational educational narration script (<i>MY_VOICEOVER_SCRIPT.md</i>).",
        "• Generating initial text-to-speech (TTS) reference audio during early prototyping solely to establish animation pacing and baseline scene timings.",
        "• Automating PDF document generation (Storyboard, Narration Script, Verification Report, and Disclosure) via ReportLab.",
    ]
    for b in bullets:
        story.append(Paragraph(b, styles["body"]))

    story.append(
        Paragraph(
            "<b>Final Voice-Over Attribution:</b> The final submitted video (<i>Gaussian_Elimination_Final_My_Voice.mp4</i>) "
            "uses student-recorded human narration by Kanishq Arora across all six scenes "
            "(<i>Assets/my_voiceover/scene_1.m4a</i> through <i>scene_6.m4a</i>). All six initial AI-generated TTS reference "
            "tracks were completely replaced via <i>Code/replace_voiceover.py</i> with consistent linear loudness normalization "
            "(-15.7 to -16.0 LUFS) while preserving natural speaking speed and pitch. No AI-generated speech appears in the final video.",
            styles["body"],
        )
    )

    story.append(
        Paragraph(
            "<b>Human Oversight & Verification:</b> All mathematical formulations, matrix entries, elementary row operations, "
            "3D plane normal vectors, and back-substitution results were independently verified using an explicit NumPy "
            "verification suite (<i>Code/math_verify.py</i>). No external copyrighted video clips or lecture audio were used.",
            styles["body"],
        )
    )

    doc.build(story)


def main():
    DOC_DIR.mkdir(parents=True, exist_ok=True)
    styles = build_styles()
    sync_report = json.loads(SYNC_REPORT_JSON.read_text()) if SYNC_REPORT_JSON.exists() else {}
    ref_timings = json.loads(AUDIO_TIMINGS.read_text()) if AUDIO_TIMINGS.exists() else {}
    vdata = json.loads(VERIFY_JSON.read_text())

    generate_storyboard(styles, sync_report)
    generate_narration_pdf(styles, sync_report, ref_timings)
    generate_math_verification_pdf(styles, vdata)
    generate_references_pdf(styles)
    print("Generated all 4 PDFs in Documentation/")


if __name__ == "__main__":
    main()
