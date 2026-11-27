"""
Scene 4: Worked Numerical Example (Target ~2 minutes)
Step-by-step Gaussian Elimination on:
    x +  y +  z = 6
   2x + 3y +  z = 11
    x + 2y + 3z = 14
Animates pivots, target highlights, curved row-operation arrows, row arithmetic,
in-place entry transformations, Row Echelon Form staircase, and back substitution.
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
        if "scene_4" in data:
            return {seg["id"]: seg["slot_duration"] for seg in data["scene_4"]["segments"]}
    return {
        "s4_01": 12.0,
        "s4_02": 10.0,
        "s4_03": 13.0,
        "s4_04": 13.0,
        "s4_05": 9.0,
        "s4_06": 13.0,
        "s4_07": 9.0,
        "s4_08": 11.0,
        "s4_09": 12.0,
        "s4_10": 14.0,
    }


class Scene4WorkedExample(Scene):
    def update_row_animated(self, mat: AugmentedMatrix, r: int, new_vals, colors=None, run_time: float = 1.1):
        """Smoothly transform each entry in row r into new_vals without replacing the matrix."""
        anims = []
        for c, val in enumerate(new_vals):
            col = colors[c] if colors else TEXT_WHITE
            old_mob = mat.entries[r][c]
            new_mob = mat.replace_entry_mob(r, c, val, color=col)
            mat.entries[r][c] = new_mob
            anims.append(ReplacementTransform(old_mob, new_mob))
        self.play(*anims, run_time=run_time)

    def construct(self):
        durs = load_timings()
        header = make_header("04", "Worked Example: Solving a 3x3 System")
        self.play(FadeIn(header, shift=DOWN * 0.15), run_time=0.6)

        # ------------------------------------------------------------------
        # Beat s4_01: Equations -> Initial Augmented Matrix
        # ------------------------------------------------------------------
        t0 = self.time
        eqs = VGroup(
            colored_equation("x + y + z = 6", font_size=36),
            colored_equation("2x + 3y + z = 11", font_size=36),
            colored_equation("x + 2y + 3z = 14", font_size=36),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to(LEFT * 3.8 + UP * 0.1)

        conv_arrow = Arrow(LEFT * 1.15, RIGHT * 0.15, color=ACCENT_X, stroke_width=3.5).move_to(LEFT * 0.65 + UP * 0.1)

        mat = AugmentedMatrix(
            [[1, 1, 1, 6], [2, 3, 1, 11], [1, 2, 3, 14]],
            show_col_headers=True,
        ).move_to(RIGHT * 2.55 + UP * 0.05)

        self.play(LaggedStart(*[Write(e) for e in eqs], lag_ratio=0.25), run_time=2.0)
        self.play(GrowArrow(conv_arrow), FadeIn(mat, shift=RIGHT * 0.25), run_time=1.4)
        pad_to_duration(self, self.time - t0 + 0.6, durs["s4_01"])

        # Move matrix to center-left workspace; set up right-hand calculation panel
        self.play(FadeOut(eqs), FadeOut(conv_arrow), run_time=0.5)
        self.play(mat.animate.move_to(LEFT * 2.65 + DOWN * 0.10), run_time=0.8)

        work_card = make_card(5.45, 4.75, stroke_color=PANEL_BORDER, fill_opacity=0.88)
        work_card.to_edge(RIGHT, buff=0.50).shift(DOWN * 0.12)
        self.play(FadeIn(work_card), run_time=0.4)

        # ------------------------------------------------------------------
        # Beat s4_02: STEP 1 - Highlight Pivot 1 and column 1 targets
        # ------------------------------------------------------------------
        t0 = self.time
        step_badge = Text("STEP 1: Eliminate Column 1", font="Helvetica Neue", font_size=22, weight=BOLD, color=PIVOT_GOLD)
        step_badge.move_to(work_card.get_top() + DOWN * 0.42)

        pivot1 = mat.make_pivot_glow(0, 0)
        target_20 = mat.make_target_box(1, 0, color=ELIM_CORAL)
        target_30 = mat.make_target_box(2, 0, color=ELIM_CORAL)

        step1_note = VGroup(
            Text("Pivot = 1  (Row 1, Col 1)", font="Helvetica Neue", font_size=21, color=PIVOT_GOLD),
            Text("Targets below pivot:  2  and  1", font="Helvetica Neue", font_size=21, color=ELIM_CORAL),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        step1_note.move_to(work_card.get_center() + UP * 0.85)

        self.play(FadeIn(step_badge), FadeIn(pivot1), run_time=0.9)
        self.play(FadeIn(target_20), FadeIn(target_30), FadeIn(step1_note), run_time=1.0)
        pad_to_duration(self, self.time - t0 + 1.7, durs["s4_02"])

        # ------------------------------------------------------------------
        # Beat s4_03: R2 -> R2 - 2*R1
        # ------------------------------------------------------------------
        t0 = self.time
        self.play(FadeOut(step1_note), run_time=0.35)

        arrow_r1_r2 = mat.make_row_arrow(0, 1, r"R_2 - 2R_1", side="left", color=ACCENT_X)
        op1_title = MathTex(r"R_2 \rightarrow R_2 - 2R_1", font_size=34, color=ACCENT_X)
        op1_title.move_to(work_card.get_top() + DOWN * 1.15)

        calc1 = VGroup(
            MathTex(r"R_2:\quad [\; 2,\;\; 3,\;\; 1 \;\mid\; 11 \;]", font_size=27, color=TEXT_WHITE),
            MathTex(r"-2R_1:\; [\,-2,\; -2,\; -2 \;\mid\; -12 \,]", font_size=27, color=ACCENT_X),
            Line(LEFT * 2.1, RIGHT * 2.1, color=TEXT_MUTED, stroke_width=1.5),
            MathTex(r"\text{New } R_2:\; [\; 0,\;\; 1,\; -1 \;\mid\; -1 \;]", font_size=27, color=SUCCESS_MINT),
        ).arrange(DOWN, buff=0.22).move_to(work_card.get_center() + DOWN * 0.45)

        self.play(Create(arrow_r1_r2), Write(op1_title), run_time=1.0)
        self.play(Write(calc1[0]), run_time=0.9)
        self.play(Write(calc1[1]), Create(calc1[2]), run_time=1.1)
        self.play(Write(calc1[3]), run_time=1.0)

        self.play(FadeOut(target_20), run_time=0.25)
        self.update_row_animated(mat, 1, [0, 1, -1, -1], colors=[SUCCESS_MINT, TEXT_WHITE, TEXT_WHITE, TEXT_WHITE], run_time=1.3)
        self.play(FadeOut(arrow_r1_r2), FadeOut(op1_title), FadeOut(calc1), run_time=0.5)
        pad_to_duration(self, self.time - t0, durs["s4_03"])

        # ------------------------------------------------------------------
        # Beat s4_04: R3 -> R3 - R1
        # ------------------------------------------------------------------
        t0 = self.time
        arrow_r1_r3 = mat.make_row_arrow(0, 2, r"R_3 - R_1", side="left", color=ACCENT_Y)
        op2_title = MathTex(r"R_3 \rightarrow R_3 - R_1", font_size=34, color=ACCENT_Y)
        op2_title.move_to(work_card.get_top() + DOWN * 1.15)

        calc2 = VGroup(
            MathTex(r"R_3:\quad [\; 1,\;\; 2,\;\; 3 \;\mid\; 14 \;]", font_size=27, color=TEXT_WHITE),
            MathTex(r"-R_1:\;\; [\,-1,\; -1,\; -1 \;\mid\; -6 \,]", font_size=27, color=ACCENT_Y),
            Line(LEFT * 2.1, RIGHT * 2.1, color=TEXT_MUTED, stroke_width=1.5),
            MathTex(r"\text{New } R_3:\; [\; 0,\;\; 1,\;\; 2 \;\mid\; 8 \;]", font_size=27, color=SUCCESS_MINT),
        ).arrange(DOWN, buff=0.22).move_to(work_card.get_center() + DOWN * 0.45)

        self.play(Create(arrow_r1_r3), Write(op2_title), run_time=1.0)
        self.play(Write(calc2[0]), run_time=0.9)
        self.play(Write(calc2[1]), Create(calc2[2]), run_time=1.0)
        self.play(Write(calc2[3]), run_time=0.9)

        self.play(FadeOut(target_30), run_time=0.25)
        self.update_row_animated(mat, 2, [0, 1, 2, 8], colors=[SUCCESS_MINT, TEXT_WHITE, TEXT_WHITE, TEXT_WHITE], run_time=1.3)
        self.play(FadeOut(arrow_r1_r3), FadeOut(op2_title), FadeOut(calc2), FadeOut(pivot1), run_time=0.5)
        pad_to_duration(self, self.time - t0, durs["s4_04"])

        # ------------------------------------------------------------------
        # Beat s4_05: STEP 2 - Move to Pivot 2 and target (2,1)
        # ------------------------------------------------------------------
        t0 = self.time
        step2_badge = Text("STEP 2: Eliminate Column 2", font="Helvetica Neue", font_size=22, weight=BOLD, color=PIVOT_GOLD)
        step2_badge.move_to(step_badge.get_center())

        pivot2 = mat.make_pivot_glow(1, 1)
        target_31 = mat.make_target_box(2, 1, color=ELIM_CORAL)
        step2_note = VGroup(
            Text("Pivot = 1  (Row 2, Col 2)", font="Helvetica Neue", font_size=21, color=PIVOT_GOLD),
            Text("Target below pivot:  1  in Row 3", font="Helvetica Neue", font_size=21, color=ELIM_CORAL),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to(work_card.get_center() + UP * 0.85)

        self.play(ReplacementTransform(step_badge, step2_badge), FadeIn(pivot2), run_time=0.9)
        self.play(FadeIn(target_31), FadeIn(step2_note), run_time=1.0)
        pad_to_duration(self, self.time - t0, durs["s4_05"])

        # ------------------------------------------------------------------
        # Beat s4_06: R3 -> R3 - R2
        # ------------------------------------------------------------------
        t0 = self.time
        self.play(FadeOut(step2_note), run_time=0.35)

        arrow_r2_r3 = mat.make_row_arrow(1, 2, r"R_3 - R_2", side="left", color=PIVOT_GOLD)
        op3_title = MathTex(r"R_3 \rightarrow R_3 - R_2", font_size=34, color=PIVOT_GOLD)
        op3_title.move_to(work_card.get_top() + DOWN * 1.15)

        calc3 = VGroup(
            MathTex(r"R_3:\quad [\; 0,\;\; 1,\;\; 2 \;\mid\; 8 \;]", font_size=27, color=TEXT_WHITE),
            MathTex(r"-R_2:\;\; [\; 0,\; -1,\;\; 1 \;\mid\; 1 \;]", font_size=27, color=PIVOT_GOLD),
            Line(LEFT * 2.1, RIGHT * 2.1, color=TEXT_MUTED, stroke_width=1.5),
            MathTex(r"\text{New } R_3:\; [\; 0,\;\; 0,\;\; 3 \;\mid\; 9 \;]", font_size=27, color=SUCCESS_MINT),
        ).arrange(DOWN, buff=0.22).move_to(work_card.get_center() + DOWN * 0.45)

        self.play(Create(arrow_r2_r3), Write(op3_title), run_time=1.0)
        self.play(Write(calc3[0]), run_time=0.9)
        self.play(Write(calc3[1]), Create(calc3[2]), run_time=1.1)
        self.play(Write(calc3[3]), run_time=0.9)

        self.play(FadeOut(target_31), run_time=0.25)
        self.update_row_animated(mat, 2, [0, 0, 3, 9], colors=[SUCCESS_MINT, SUCCESS_MINT, TEXT_WHITE, TEXT_WHITE], run_time=1.3)
        self.play(FadeOut(arrow_r2_r3), FadeOut(op3_title), FadeOut(calc3), FadeOut(pivot2), run_time=0.5)
        pad_to_duration(self, self.time - t0, durs["s4_06"])

        # ------------------------------------------------------------------
        # Beat s4_07: Row Echelon Form achieved! Highlight staircase & pivots
        # ------------------------------------------------------------------
        t0 = self.time
        ref_badge = Text("Row Echelon Form Achieved!", font="Helvetica Neue", font_size=22, weight=BOLD, color=SUCCESS_MINT)
        ref_badge.move_to(step2_badge.get_center())

        all_pivots = VGroup(
            mat.make_pivot_glow(0, 0),
            mat.make_pivot_glow(1, 1),
            mat.make_pivot_glow(2, 2),
        )
        # Staircase guide line beneath pivots
        p00 = mat.get_entry_pos(0, 0)
        p11 = mat.get_entry_pos(1, 1)
        p22 = mat.get_entry_pos(2, 2)
        stair = VMobject(color=PIVOT_GOLD, stroke_width=2.6)
        stair.set_points_as_corners([
            [p00[0] - 0.36, p00[1] - 0.34, 0],
            [(p00[0] + p11[0]) / 2, p00[1] - 0.34, 0],
            [(p00[0] + p11[0]) / 2, p11[1] - 0.34, 0],
            [(p11[0] + p22[0]) / 2, p11[1] - 0.34, 0],
            [(p11[0] + p22[0]) / 2, p22[1] - 0.34, 0],
            [p22[0] + 0.36, p22[1] - 0.34, 0],
        ])

        ref_summary = VGroup(
            Text("Pivots:  1,  1,  3", font="Helvetica Neue", font_size=23, weight=SEMIBOLD, color=PIVOT_GOLD),
            Text("All entries below pivots are 0", font="Helvetica Neue", font_size=21, color=SUCCESS_MINT),
            Text("Ready for Back Substitution!", font="Helvetica Neue", font_size=21, color=TEXT_WHITE),
        ).arrange(DOWN, buff=0.28).move_to(work_card.get_center() + DOWN * 0.25)

        self.play(ReplacementTransform(step2_badge, ref_badge), FadeIn(all_pivots), Create(stair), run_time=1.3)
        self.play(FadeIn(ref_summary, shift=UP * 0.15), run_time=1.0)
        pad_to_duration(self, self.time - t0, durs["s4_07"])

        # ------------------------------------------------------------------
        # Beat s4_08: STEP 3 - Back Substitution (Row 3 -> z = 3)
        # ------------------------------------------------------------------
        t0 = self.time
        self.play(FadeOut(ref_summary), FadeOut(all_pivots), FadeOut(stair), run_time=0.5)
        step3_badge = Text("STEP 3: Back Substitution", font="Helvetica Neue", font_size=22, weight=BOLD, color=ACCENT_X)
        step3_badge.move_to(ref_badge.get_center())
        self.play(ReplacementTransform(ref_badge, step3_badge), run_time=0.5)

        r3_box = SurroundingRectangle(mat.get_row(2), color=ACCENT_Z, buff=0.10, corner_radius=0.08)
        bs_z = MathTex(r"\text{Row 3: }\; 3z = 9 \;\Rightarrow\; z = 3", font_size=30, color=TEXT_WHITE)
        bs_z[0][-3:].set_color(ACCENT_Z)
        bs_z.move_to(work_card.get_top() + DOWN * 1.25)

        self.play(Create(r3_box), Write(bs_z), run_time=1.8)
        self.play(Indicate(bs_z, color=ACCENT_Z), run_time=0.8)
        pad_to_duration(self, self.time - t0, durs["s4_08"])

        # ------------------------------------------------------------------
        # Beat s4_09: Row 2 -> y = 2
        # ------------------------------------------------------------------
        t0 = self.time
        r2_box = SurroundingRectangle(mat.get_row(1), color=ACCENT_Y, buff=0.10, corner_radius=0.08)
        bs_y1 = MathTex(r"\text{Row 2: }\; y - z = -1", font_size=28, color=TEXT_WHITE)
        bs_y2 = MathTex(r"y - 3 = -1 \;\Rightarrow\; y = 2", font_size=30, color=TEXT_WHITE)
        bs_y2[0][-3:].set_color(ACCENT_Y)
        bs_y_grp = VGroup(bs_y1, bs_y2).arrange(DOWN, buff=0.16).next_to(bs_z, DOWN, buff=0.38)

        self.play(ReplacementTransform(r3_box, r2_box), Write(bs_y1), run_time=1.3)
        self.play(Write(bs_y2), run_time=1.4)
        self.play(Indicate(bs_y2, color=ACCENT_Y), run_time=0.7)
        pad_to_duration(self, self.time - t0, durs["s4_09"])

        # ------------------------------------------------------------------
        # Beat s4_10: Row 1 -> x = 1 and Final Solution Box
        # ------------------------------------------------------------------
        t0 = self.time
        r1_box = SurroundingRectangle(mat.get_row(0), color=ACCENT_X, buff=0.10, corner_radius=0.08)
        bs_x1 = MathTex(r"\text{Row 1: }\; x + y + z = 6", font_size=28, color=TEXT_WHITE)
        bs_x2 = MathTex(r"x + 2 + 3 = 6 \;\Rightarrow\; x = 1", font_size=30, color=TEXT_WHITE)
        bs_x2[0][-3:].set_color(ACCENT_X)
        bs_x_grp = VGroup(bs_x1, bs_x2).arrange(DOWN, buff=0.16).next_to(bs_y_grp, DOWN, buff=0.38)

        sol_box = make_card(5.45, 0.92, stroke_color=SUCCESS_MINT, fill_opacity=0.95)
        sol_box.next_to(mat, DOWN, buff=0.45)
        sol_txt = MathTex(r"x = 1,\quad y = 2,\quad z = 3", font_size=36, color=SUCCESS_MINT)
        sol_txt.move_to(sol_box.get_center())

        self.play(ReplacementTransform(r2_box, r1_box), Write(bs_x1), run_time=1.3)
        self.play(Write(bs_x2), run_time=1.4)
        self.play(FadeOut(r1_box), FadeIn(sol_box), Write(sol_txt), run_time=1.2)
        self.play(Circumscribe(VGroup(sol_box, sol_txt), color=SUCCESS_MINT), run_time=1.0)
        pad_to_duration(self, self.time - t0, durs["s4_10"])

        self.play(
            FadeOut(VGroup(header, mat, work_card, step3_badge, bs_z, bs_y_grp, bs_x_grp, sol_box, sol_txt)),
            run_time=0.6,
        )
