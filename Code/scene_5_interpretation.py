"""
Scene 5: Mathematical Interpretation & Verification (Target ~35-45 seconds)
Verifies (x, y, z) = (1, 2, 3) in all three original equations, then returns
to 3D space to show the original planes AND the equivalent Row Echelon Form planes
sharing the exact same intersection point (1, 2, 3).
"""

import json
from pathlib import Path
import numpy as np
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
    colored_equation,
    make_card,
    make_header,
    pad_to_duration,
)
from scene_3_visualisation import make_plane_patch

TIMINGS_PATH = Path(__file__).resolve().parent.parent / "Assets" / "audio" / "timings.json"


def load_timings():
    if TIMINGS_PATH.exists():
        data = json.loads(TIMINGS_PATH.read_text())
        if "scene_5" in data:
            return {seg["id"]: seg["slot_duration"] for seg in data["scene_5"]["segments"]}
    return {"s5_01": 8.0, "s5_02": 14.0, "s5_03": 9.5, "s5_04": 10.5}


class Scene5Interpretation(ThreeDScene):
    def construct(self):
        durs = load_timings()
        header = make_header("05", "Verification & Mathematical Meaning")
        self.add_fixed_in_frame_mobjects(header)
        self.play(FadeIn(header), run_time=0.6)

        # ------------------------------------------------------------------
        # Beat s5_01: Show Solution & Original Equations
        # ------------------------------------------------------------------
        t0 = self.time
        sol_banner = make_card(6.6, 0.88, stroke_color=SUCCESS_MINT, fill_opacity=0.92)
        sol_banner.move_to(UP * 2.15)
        sol_tex = MathTex(r"\text{Solution: }\; x = 1,\;\; y = 2,\;\; z = 3", font_size=34, color=SUCCESS_MINT)
        sol_tex.move_to(sol_banner.get_center())

        orig_eqs = VGroup(
            colored_equation("x + y + z = 6", font_size=38),
            colored_equation("2x + 3y + z = 11", font_size=38),
            colored_equation("x + 2y + 3z = 14", font_size=38),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.58).move_to(LEFT * 3.2 + DOWN * 0.35)

        self.add_fixed_in_frame_mobjects(sol_banner, sol_tex, orig_eqs)
        self.play(FadeIn(sol_banner), Write(sol_tex), LaggedStart(*[Write(e) for e in orig_eqs], lag_ratio=0.2), run_time=2.2)
        pad_to_duration(self, self.time - t0 + 0.6, durs["s5_01"])

        # ------------------------------------------------------------------
        # Beat s5_02: Substitute (1, 2, 3) into all 3 equations
        # ------------------------------------------------------------------
        t0 = self.time
        checks = VGroup(
            MathTex(r"1 + 2 + 3 = 6 \;\;\checkmark", font_size=36, color=SUCCESS_MINT),
            MathTex(r"2(1) + 3(2) + 3 = 11 \;\;\checkmark", font_size=36, color=SUCCESS_MINT),
            MathTex(r"1 + 2(2) + 3(3) = 14 \;\;\checkmark", font_size=36, color=SUCCESS_MINT),
        )
        for chk, eq in zip(checks, orig_eqs):
            chk.next_to(eq, RIGHT, buff=0.85)
            chk.set_y(eq.get_y())

        self.add_fixed_in_frame_mobjects(checks)
        for chk in checks:
            self.play(Write(chk), run_time=1.6)
            self.play(Indicate(chk, color=PIVOT_GOLD), run_time=0.5)
        pad_to_duration(self, self.time - t0, durs["s5_02"])

        # ------------------------------------------------------------------
        # Beat s5_03: Return to 3D Space with (1, 2, 3) highlighted
        # ------------------------------------------------------------------
        t0 = self.time
        self.play(FadeOut(sol_banner), FadeOut(sol_tex), FadeOut(orig_eqs), FadeOut(checks), run_time=0.6)
        self.remove_fixed_in_frame_mobjects(sol_banner, sol_tex, orig_eqs, checks)

        self.set_camera_orientation(phi=66 * DEGREES, theta=-48 * DEGREES, zoom=0.88)
        axes = ThreeDAxes(
            x_range=[-2, 5, 1],
            y_range=[-1, 6, 1],
            z_range=[-1, 6, 1],
            x_length=6.2,
            y_length=6.2,
            z_length=5.2,
            axis_config={"color": TEXT_MUTED, "stroke_width": 2.0, "include_tip": True},
        ).shift(LEFT * 1.4 + DOWN * 0.3)

        p0 = np.array([1.0, 2.0, 3.0])
        p1 = make_plane_patch(axes, np.array([1.0, 1.0, 1.0]), p0, ACCENT_X)
        p2 = make_plane_patch(axes, np.array([2.0, 3.0, 1.0]), p0, ACCENT_Y)
        p3 = make_plane_patch(axes, np.array([1.0, 2.0, 3.0]), p0, ACCENT_Z)
        pt = Sphere(radius=0.18, resolution=(16, 16)).set_color(PIVOT_GOLD).move_to(axes.c2p(1, 2, 3))

        hud = make_card(4.6, 3.2, stroke_color=PANEL_BORDER, fill_opacity=0.88)
        hud.to_edge(RIGHT, buff=0.45).shift(DOWN * 0.1)
        hud_lbl = VGroup(
            Text("Intersection Point", font="Helvetica Neue", font_size=22, weight=BOLD, color=PIVOT_GOLD),
            MathTex(r"(x, y, z) = (1, 2, 3)", font_size=32, color=SUCCESS_MINT),
            Text("Original System Planes", font="Helvetica Neue", font_size=19, color=TEXT_MUTED),
        ).arrange(DOWN, buff=0.25).move_to(hud.get_center())

        self.add_fixed_in_frame_mobjects(hud, hud_lbl)
        self.play(Create(axes), Create(p1), Create(p2), Create(p3), GrowFromCenter(pt), FadeIn(hud), FadeIn(hud_lbl), run_time=2.2)
        self.move_camera(theta=-25 * DEGREES, run_time=2.2)
        pad_to_duration(self, self.time - t0, durs["s5_03"])

        # ------------------------------------------------------------------
        # Beat s5_04: Transform to Equivalent Row-Echelon Planes (z=3, y-z=-1)
        # ------------------------------------------------------------------
        t0 = self.time
        # Equivalent REF system:
        #   x + y + z = 6  (same p1)
        #   y - z = -1     (normal [0, 1, -1])
        #   3z = 9 => z = 3 (normal [0, 0, 1])
        p2_ref = make_plane_patch(axes, np.array([0.0, 1.0, -1.0]), p0, ACCENT_Y)
        p3_ref = make_plane_patch(axes, np.array([0.0, 0.0, 1.0]), p0, ACCENT_Z)

        hud_lbl_ref = VGroup(
            Text("Equivalent Echelon System", font="Helvetica Neue", font_size=21, weight=BOLD, color=ACCENT_X),
            MathTex(r"x + y + z = 6", font_size=26, color=ACCENT_X),
            MathTex(r"y - z = -1", font_size=26, color=ACCENT_Y),
            MathTex(r"z = 3", font_size=26, color=ACCENT_Z),
            Text("Same point (1, 2, 3)!", font="Helvetica Neue", font_size=20, weight=BOLD, color=SUCCESS_MINT),
        ).arrange(DOWN, buff=0.18).move_to(hud.get_center())

        self.add_fixed_in_frame_mobjects(hud_lbl_ref)
        self.remove_fixed_in_frame_mobjects(hud_lbl)
        self.play(
            FadeOut(hud_lbl),
            FadeIn(hud_lbl_ref),
            ReplacementTransform(p2, p2_ref),
            ReplacementTransform(p3, p3_ref),
            run_time=2.2,
        )
        self.move_camera(theta=-55 * DEGREES, phi=68 * DEGREES, run_time=2.0)
        pad_to_duration(self, self.time - t0, durs["s5_04"])

        self.play(
            FadeOut(VGroup(axes, p1, p2_ref, p3_ref, pt)),
            FadeOut(VGroup(header, hud, hud_lbl_ref)),
            run_time=0.6,
        )
