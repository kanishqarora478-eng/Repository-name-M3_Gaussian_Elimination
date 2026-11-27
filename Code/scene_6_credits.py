"""
Scene 6: Summary and Credits (Target ~25-35 seconds)
Presents the three major takeaways and ends with a clean academic closing frame
containing project title, subject, student details, references, and AI disclosure.
"""

import json
from pathlib import Path
from manim import *

from common import (
    ACCENT_X,
    ACCENT_Y,
    ACCENT_Z,
    BG_NAVY,
    PANEL_BG,
    PANEL_BORDER,
    PIVOT_GOLD,
    SUCCESS_MINT,
    TEXT_MUTED,
    TEXT_WHITE,
    make_card,
    make_header,
    pad_to_duration,
)

TIMINGS_PATH = Path(__file__).resolve().parent.parent / "Assets" / "audio" / "timings.json"


def load_timings():
    if TIMINGS_PATH.exists():
        data = json.loads(TIMINGS_PATH.read_text())
        if "scene_6" in data:
            return {seg["id"]: seg["slot_duration"] for seg in data["scene_6"]["segments"]}
    return {"s6_01": 9.5, "s6_02": 13.5, "s6_03": 8.0}


class Scene6Credits(Scene):
    def construct(self):
        durs = load_timings()
        header = make_header("06", "Key Takeaways & Credits")
        self.play(FadeIn(header, shift=DOWN * 0.15), run_time=0.6)

        # ------------------------------------------------------------------
        # Beat s6_01 & s6_02: Three Major Takeaways
        # ------------------------------------------------------------------
        t0 = self.time
        takeaways = [
            ("01", "Augmented Matrix", "Converts a system of linear equations into a compact matrix [A | b].", ACCENT_X),
            ("02", "Elementary Row Operations", "Simplify the matrix into Row Echelon Form while preserving solutions.", ACCENT_Y),
            ("03", "Back Substitution", "Unlocks each unknown variable cleanly from the bottom row upward.", PIVOT_GOLD),
        ]

        cards = VGroup()
        for num, heading, desc, col in takeaways:
            box = make_card(11.4, 1.38, stroke_color=col, fill_opacity=0.88)
            badge = Text(num, font="Helvetica Neue", font_size=30, weight=BOLD, color=col)
            badge.move_to(box.get_left() + RIGHT * 0.58)
            h_txt = Text(heading, font="Helvetica Neue", font_size=24, weight=BOLD, color=TEXT_WHITE)
            d_txt = Text(desc, font="Helvetica Neue", font_size=19, color=TEXT_MUTED)
            txt_grp = VGroup(h_txt, d_txt).arrange(DOWN, aligned_edge=LEFT, buff=0.10)
            txt_grp.next_to(badge, RIGHT, buff=0.45)
            cards.add(VGroup(box, badge, txt_grp))

        cards.arrange(DOWN, buff=0.35).move_to(DOWN * 0.15)

        self.play(FadeIn(cards[0], shift=RIGHT * 0.25), run_time=1.3)
        pad_to_duration(self, self.time - t0 + 0.6, durs["s6_01"])

        t0 = self.time
        self.play(FadeIn(cards[1], shift=RIGHT * 0.25), run_time=1.4)
        self.wait(0.8)
        self.play(FadeIn(cards[2], shift=RIGHT * 0.25), run_time=1.4)
        pad_to_duration(self, self.time - t0, durs["s6_02"])

        # ------------------------------------------------------------------
        # Beat s6_03: Professional Closing Credits Frame
        # ------------------------------------------------------------------
        t0 = self.time
        self.play(FadeOut(cards), FadeOut(header), run_time=0.6)

        credit_card = make_card(11.6, 6.2, stroke_color=ACCENT_X, fill_opacity=0.94)
        proj_title = Text("Gaussian Elimination", font="Helvetica Neue", font_size=40, weight=BOLD, color=ACCENT_X)
        subj = Text("Subject: Linear Algebra and Calculus (M3)", font="Helvetica Neue", font_size=23, color=TEXT_WHITE)
        student = Text("Student Name: Kanishq Arora   |   Student ID: [INSERT STUDENT ID]", font="Helvetica Neue", font_size=21, weight=SEMIBOLD, color=PIVOT_GOLD)

        sep = Line(LEFT * 5.0, RIGHT * 5.0, color=PANEL_BORDER, stroke_width=1.6)

        refs_head = Text("References", font="Helvetica Neue", font_size=19, weight=BOLD, color=ACCENT_Y)
        refs_body = Text(
            "• G. Strang, Introduction to Linear Algebra   • H. Anton, Elementary Linear Algebra\n"
            "• Manim Community Edition (manim.community)   • NumPy & FFmpeg",
            font="Helvetica Neue",
            font_size=16,
            color=TEXT_MUTED,
            line_spacing=1.25,
        )

        ai_head = Text("AI Tool Disclosure", font="Helvetica Neue", font_size=19, weight=BOLD, color=SUCCESS_MINT)
        ai_body = Text(
            "AI assistance was used for Manim animation scaffolding, narration synthesis, and documentation formatting.\n"
            "All mathematical derivations, row operations, and 3D plane equations were verified independently with NumPy.",
            font="Helvetica Neue",
            font_size=15,
            color=TEXT_MUTED,
            line_spacing=1.25,
        )

        content = VGroup(
            proj_title,
            subj,
            student,
            sep,
            refs_head,
            refs_body,
            ai_head,
            ai_body,
        ).arrange(DOWN, buff=0.22).move_to(credit_card.get_center())

        closing = VGroup(credit_card, content).move_to(ORIGIN)
        self.play(FadeIn(closing, scale=0.96), run_time=1.2)
        pad_to_duration(self, self.time - t0, durs["s6_03"])
        self.play(FadeOut(closing), run_time=0.6)
