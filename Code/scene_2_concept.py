"""
Scene 2: Concept Introduction (Target ~40-50 seconds)
Introduces Gaussian Elimination, coefficient matrix, augmented matrix,
row echelon form, pivot elements, and the three elementary row operations.
"""

import json
from pathlib import Path
from manim import *

from common import (
    ACCENT_X,
    ACCENT_Y,
    ACCENT_Z,
    BG_NAVY,
    ELIM_CORAL,
    PANEL_BG,
    PANEL_BORDER,
    PIVOT_GOLD,
    SUCCESS_MINT,
    TEXT_MUTED,
    TEXT_WHITE,
    AugmentedMatrix,
    colored_equation,
    make_card,
    make_header,
    pad_to_duration,
)

TIMINGS_PATH = Path(__file__).resolve().parent.parent / "Assets" / "audio" / "timings.json"


def load_timings():
    if TIMINGS_PATH.exists():
        data = json.loads(TIMINGS_PATH.read_text())
        if "scene_2" in data:
            return {seg["id"]: seg["slot_duration"] for seg in data["scene_2"]["segments"]}
    return {"s2_01": 7.5, "s2_02": 11.5, "s2_03": 11.5, "s2_04": 11.5, "s2_05": 6.0}


class Scene2Concept(Scene):
    def construct(self):
        durs = load_timings()
        header = make_header("02", "Matrix Representation & Row Operations")
        self.play(FadeIn(header, shift=DOWN * 0.15), run_time=0.6)

        # ------------------------------------------------------------------
        # Beat s2_01: Introduce Gaussian Elimination + System of Equations
        # ------------------------------------------------------------------
        t0 = self.time
        eqs = VGroup(
            colored_equation("x + y + z = 6", font_size=40),
            colored_equation("2x + 3y + z = 11", font_size=40),
            colored_equation("x + 2y + 3z = 14", font_size=40),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.42)
        eq_title = Text("System of Linear Equations", font="Helvetica Neue", font_size=24, weight=SEMIBOLD, color=ACCENT_X)
        sys_group = VGroup(eq_title, eqs).arrange(DOWN, buff=0.35).move_to(ORIGIN)

        self.play(FadeIn(eq_title), run_time=0.6)
        self.play(LaggedStart(*[Write(eq) for eq in eqs], lag_ratio=0.25), run_time=2.0)
        pad_to_duration(self, self.time - t0 + 0.6, durs["s2_01"])

        # ------------------------------------------------------------------
        # Beat s2_02: Coefficient Matrix -> Augmented Matrix [A | b]
        # ------------------------------------------------------------------
        t0 = self.time
        self.play(sys_group.animate.shift(LEFT * 3.5), run_time=0.8)

        arrow_conv = Arrow(LEFT * 0.8, RIGHT * 0.4, color=ACCENT_X, stroke_width=3.5)
        arrow_conv.move_to(ORIGIN + DOWN * 0.2)

        aug = AugmentedMatrix(
            [[1, 1, 1, 6], [2, 3, 1, 11], [1, 2, 3, 14]],
            show_col_headers=True,
        ).move_to(RIGHT * 3.1 + DOWN * 0.15)

        coeff_brace = Brace(VGroup(aug.get_entry(2, 0), aug.get_entry(2, 2)), DOWN, color=ACCENT_Y)
        coeff_lbl = Text("Coefficient Matrix A", font="Helvetica Neue", font_size=20, color=ACCENT_Y)
        coeff_lbl.next_to(coeff_brace, DOWN, buff=0.14)

        rhs_brace = Brace(aug.get_entry(2, 3), DOWN, color=PIVOT_GOLD)
        rhs_lbl = Text("Constants b", font="Helvetica Neue", font_size=20, color=PIVOT_GOLD)
        rhs_lbl.next_to(rhs_brace, DOWN, buff=0.14)

        aug_title = Text("Augmented Matrix  [ A | b ]", font="Helvetica Neue", font_size=24, weight=SEMIBOLD, color=TEXT_WHITE)
        aug_title.next_to(aug, UP, buff=0.35)

        self.play(GrowArrow(arrow_conv), FadeIn(aug_title), run_time=0.8)
        self.play(Create(aug.left_bracket), Create(aug.right_bracket), FadeIn(aug.col_headers), run_time=0.9)

        # Animate coefficient entries first
        coeff_entries = VGroup(*[aug.get_entry(r, c) for r in range(3) for c in range(3)])
        self.play(
            LaggedStart(*[FadeIn(m, scale=1.15) for m in coeff_entries], lag_ratio=0.06),
            GrowFromCenter(coeff_brace),
            FadeIn(coeff_lbl),
            run_time=1.8,
        )

        # Animate augmentation bar & constants
        rhs_entries = VGroup(*[aug.get_entry(r, 3) for r in range(3)])
        self.play(
            Create(aug.aug_bar),
            LaggedStart(*[FadeIn(m, shift=RIGHT * 0.2) for m in rhs_entries], lag_ratio=0.12),
            GrowFromCenter(rhs_brace),
            FadeIn(rhs_lbl),
            run_time=1.6,
        )
        pad_to_duration(self, self.time - t0, durs["s2_02"])

        # ------------------------------------------------------------------
        # Beat s2_03: Explain rows/columns, Row Echelon Form, and Pivots
        # ------------------------------------------------------------------
        t0 = self.time
        self.play(
            FadeOut(sys_group),
            FadeOut(arrow_conv),
            FadeOut(coeff_brace),
            FadeOut(coeff_lbl),
            FadeOut(rhs_brace),
            FadeOut(rhs_lbl),
            run_time=0.6,
        )
        aug_all = VGroup(aug_title, aug)
        self.play(aug_all.animate.move_to(LEFT * 3.35 + DOWN * 0.05), run_time=0.8)

        row_box = SurroundingRectangle(aug.get_row(0), color=ACCENT_X, buff=0.10, corner_radius=0.08)
        row_note = Text("Each row = 1 equation", font="Helvetica Neue", font_size=20, color=ACCENT_X)
        row_note.next_to(aug, DOWN, buff=0.35)
        self.play(Create(row_box), FadeIn(row_note), run_time=0.8)
        self.wait(0.8)
        self.play(FadeOut(row_box), FadeOut(row_note), run_time=0.4)

        # Show Row Echelon Form goal on the right
        ref_matrix = AugmentedMatrix(
            [[1, "*", "*", "*"], [0, 1, "*", "*"], [0, 0, 1, "*"]],
            show_col_headers=False,
        ).move_to(RIGHT * 3.25 + DOWN * 0.15)
        ref_title = Text("Goal: Row Echelon Form", font="Helvetica Neue", font_size=24, weight=SEMIBOLD, color=PIVOT_GOLD)
        ref_title.next_to(ref_matrix, UP, buff=0.42)

        arrow_goal = Arrow(LEFT * 0.45, RIGHT * 0.55, color=PIVOT_GOLD, stroke_width=3.5)
        arrow_goal.move_to(ORIGIN + DOWN * 0.15)

        self.play(GrowArrow(arrow_goal), FadeIn(ref_title), FadeIn(ref_matrix), run_time=1.2)

        # Highlight staircase + pivots + zeros
        pivots = VGroup(
            ref_matrix.make_pivot_glow(0, 0),
            ref_matrix.make_pivot_glow(1, 1),
            ref_matrix.make_pivot_glow(2, 2),
        )
        zeros = VGroup(
            ref_matrix.get_entry(1, 0),
            ref_matrix.get_entry(2, 0),
            ref_matrix.get_entry(2, 1),
        )
        pivot_lbl = Text("Pivots (leading entries)", font="Helvetica Neue", font_size=20, color=PIVOT_GOLD)
        zero_lbl = Text("Zeros below every pivot", font="Helvetica Neue", font_size=20, color=SUCCESS_MINT)
        lbl_stack = VGroup(pivot_lbl, zero_lbl).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        lbl_stack.next_to(ref_matrix, DOWN, buff=0.32)

        self.play(FadeIn(pivots), FadeIn(pivot_lbl), run_time=1.0)
        self.play(zeros.animate.set_color(SUCCESS_MINT), FadeIn(zero_lbl), run_time=1.0)
        pad_to_duration(self, self.time - t0, durs["s2_03"])

        # ------------------------------------------------------------------
        # Beat s2_04: The Three Elementary Row Operations
        # ------------------------------------------------------------------
        t0 = self.time
        self.play(
            FadeOut(aug_all),
            FadeOut(arrow_goal),
            FadeOut(ref_title),
            FadeOut(ref_matrix),
            FadeOut(pivots),
            FadeOut(lbl_stack),
            run_time=0.6,
        )

        ops_heading = Text("Three Elementary Row Operations", font="Helvetica Neue", font_size=30, weight=BOLD, color=TEXT_WHITE)
        ops_heading.move_to(UP * 2.15)
        self.play(FadeIn(ops_heading), run_time=0.5)

        op_specs = [
            ("1. Interchange Two Rows", r"R_i \leftrightarrow R_j", ACCENT_X),
            ("2. Multiply Row by Non-Zero Scalar", r"R_i \rightarrow k\,R_i \;\; (k \neq 0)", ACCENT_Y),
            ("3. Add Multiple of Another Row", r"R_i \rightarrow R_i + k\,R_j", PIVOT_GOLD),
        ]
        op_cards = VGroup()
        for title_s, tex_s, col in op_specs:
            c_box = make_card(3.85, 2.75, stroke_color=col, fill_opacity=0.88)
            t_mob = Text(title_s, font="Helvetica Neue", font_size=20, weight=BOLD, color=col)
            t_mob.move_to(c_box.get_top() + DOWN * 0.48)
            m_mob = MathTex(tex_s, font_size=34, color=TEXT_WHITE)
            m_mob.move_to(c_box.get_center() + DOWN * 0.15)
            op_cards.add(VGroup(c_box, t_mob, m_mob))

        op_cards.arrange(RIGHT, buff=0.45).move_to(UP * 0.1)

        for card in op_cards:
            self.play(FadeIn(card, shift=UP * 0.2), run_time=1.6)

        # Mini visual swap demonstration on card 1
        r_a = Line(LEFT * 0.7, RIGHT * 0.7, color=ACCENT_X, stroke_width=5).move_to(op_cards[0].get_bottom() + UP * 0.55)
        r_b = Line(LEFT * 0.7, RIGHT * 0.7, color=TEXT_WHITE, stroke_width=5).move_to(op_cards[0].get_bottom() + UP * 0.30)
        self.play(FadeIn(r_a), FadeIn(r_b), run_time=0.4)
        self.play(r_a.animate.move_to(r_b.get_center()), r_b.animate.move_to(r_a.get_center()), run_time=0.8)

        pad_to_duration(self, self.time - t0, durs["s2_04"])

        # ------------------------------------------------------------------
        # Beat s2_05: Why solution set is preserved
        # ------------------------------------------------------------------
        t0 = self.time
        safe_box = make_card(11.6, 1.15, stroke_color=SUCCESS_MINT, fill_opacity=0.92)
        safe_txt = Text(
            "Every operation is reversible  ->  The solution set stays identical!",
            font="Helvetica Neue",
            font_size=26,
            weight=SEMIBOLD,
            color=SUCCESS_MINT,
        ).move_to(safe_box.get_center())
        safe_group = VGroup(safe_box, safe_txt).to_edge(DOWN, buff=0.45)

        self.play(FadeIn(safe_group, shift=UP * 0.2), run_time=0.9)
        self.play(Indicate(safe_txt, color=TEXT_WHITE), run_time=0.8)
        pad_to_duration(self, self.time - t0, durs["s2_05"])
        self.play(FadeOut(VGroup(header, ops_heading, op_cards, r_a, r_b, safe_group)), run_time=0.5)
