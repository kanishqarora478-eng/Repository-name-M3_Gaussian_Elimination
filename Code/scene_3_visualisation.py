"""
Scene 3: Visual Intuition in 3D Space (Target ~45-55 seconds)
Visualizes the exact 3 equations as three mathematically accurate planes in 3D,
shows their pairwise intersection line and unique intersection point (1, 2, 3),
and bridges back to the augmented matrix.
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
        if "scene_3" in data:
            return {seg["id"]: seg["slot_duration"] for seg in data["scene_3"]["segments"]}
    return {"s3_01": 9.0, "s3_02": 8.5, "s3_03": 10.0, "s3_04": 12.5, "s3_05": 10.0}


def make_plane_patch(axes: ThreeDAxes, normal: np.ndarray, p0: np.ndarray, color, half_span: float = 2.2) -> Surface:
    """
    Build an exact parametric Surface patch centered at p0 = (1, 2, 3) using two
    orthonormal tangent vectors perpendicular to `normal`. Every point on the patch
    satisfies normal . x = normal . p0 with zero approximation error.
    """
    n = normal / np.linalg.norm(normal)
    ref = np.array([1.0, 0.0, 0.0]) if abs(n[0]) < 0.8 else np.array([0.0, 1.0, 0.0])
    u_vec = np.cross(n, ref)
    u_vec /= np.linalg.norm(u_vec)
    v_vec = np.cross(n, u_vec)
    v_vec /= np.linalg.norm(v_vec)

    def surf_func(u, v):
        pt = p0 + u * u_vec + v * v_vec
        return axes.c2p(pt[0], pt[1], pt[2])

    return Surface(
        surf_func,
        u_range=[-half_span, half_span],
        v_range=[-half_span, half_span],
        resolution=(12, 12),
        fill_color=color,
        fill_opacity=0.38,
        stroke_color=color,
        stroke_width=0.9,
        stroke_opacity=0.65,
    )


class Scene3Visualisation(ThreeDScene):
    def construct(self):
        durs = load_timings()
        header = make_header("03", "Geometric Intuition in 3D Space")
        self.add_fixed_in_frame_mobjects(header)
        self.play(FadeIn(header), run_time=0.6)

        # ------------------------------------------------------------------
        # Beat s3_01: Set up 3D Axes centered near (1, 2, 3)
        # ------------------------------------------------------------------
        t0 = self.time
        self.set_camera_orientation(phi=68 * DEGREES, theta=-48 * DEGREES, zoom=0.88)

        axes = ThreeDAxes(
            x_range=[-2, 5, 1],
            y_range=[-1, 6, 1],
            z_range=[-1, 6, 1],
            x_length=6.4,
            y_length=6.4,
            z_length=5.4,
            axis_config={"color": TEXT_MUTED, "stroke_width": 2.0, "include_tip": True},
        ).shift(LEFT * 1.3 + DOWN * 0.35)

        x_lbl = axes.get_x_axis_label(MathTex("x", color=ACCENT_X, font_size=34))
        y_lbl = axes.get_y_axis_label(MathTex("y", color=ACCENT_Y, font_size=34))
        z_lbl = axes.get_z_axis_label(MathTex("z", color=ACCENT_Z, font_size=34))

        hud_card = make_card(4.5, 4.7, stroke_color=PANEL_BORDER, fill_opacity=0.86)
        hud_card.to_edge(RIGHT, buff=0.45).shift(DOWN * 0.2)
        hud_title = Text("3D Plane Equations", font="Helvetica Neue", font_size=22, weight=BOLD, color=TEXT_WHITE)
        hud_title.move_to(hud_card.get_top() + DOWN * 0.40)

        self.add_fixed_in_frame_mobjects(hud_card, hud_title)
        self.play(
            Create(axes),
            FadeIn(x_lbl),
            FadeIn(y_lbl),
            FadeIn(z_lbl),
            FadeIn(hud_card),
            FadeIn(hud_title),
            run_time=1.8,
        )
        pad_to_duration(self, self.time - t0 + 0.6, durs["s3_01"])

        p0 = np.array([1.0, 2.0, 3.0])
        n1 = np.array([1.0, 1.0, 1.0])
        n2 = np.array([2.0, 3.0, 1.0])
        n3 = np.array([1.0, 2.0, 3.0])

        # ------------------------------------------------------------------
        # Beat s3_02: Plane 1 (x + y + z = 6)
        # ------------------------------------------------------------------
        t0 = self.time
        plane1 = make_plane_patch(axes, n1, p0, ACCENT_X)
        eq1_tag = colored_equation("x + y + z = 6", font_size=30)
        eq1_dot = Dot(color=ACCENT_X, radius=0.09)
        eq1_row = VGroup(eq1_dot, eq1_tag).arrange(RIGHT, buff=0.18)
        eq1_row.move_to(hud_card.get_top() + DOWN * 1.10)
        self.add_fixed_in_frame_mobjects(eq1_row)

        self.play(Create(plane1), FadeIn(eq1_row), run_time=1.8)
        self.move_camera(theta=-35 * DEGREES, run_time=1.5)
        pad_to_duration(self, self.time - t0, durs["s3_02"])

        # ------------------------------------------------------------------
        # Beat s3_03: Plane 2 (2x + 3y + z = 11) + Intersection Line
        # ------------------------------------------------------------------
        t0 = self.time
        plane2 = make_plane_patch(axes, n2, p0, ACCENT_Y)
        eq2_tag = colored_equation("2x + 3y + z = 11", font_size=30)
        eq2_dot = Dot(color=ACCENT_Y, radius=0.09)
        eq2_row = VGroup(eq2_dot, eq2_tag).arrange(RIGHT, buff=0.18)
        eq2_row.next_to(eq1_row, DOWN, aligned_edge=LEFT, buff=0.35)
        self.add_fixed_in_frame_mobjects(eq2_row)

        # Pairwise intersection line L12: p0 + t * (n1 x n2)/|n1 x n2|
        d12 = np.cross(n1, n2)
        d12 = d12 / np.linalg.norm(d12)
        line12 = Line3D(
            start=axes.c2p(*(p0 - 2.3 * d12)),
            end=axes.c2p(*(p0 + 2.3 * d12)),
            color=TEXT_WHITE,
            thickness=0.028,
        )

        self.play(Create(plane2), FadeIn(eq2_row), run_time=1.8)
        self.play(Create(line12), run_time=1.2)
        self.move_camera(theta=-62 * DEGREES, phi=64 * DEGREES, run_time=1.6)
        pad_to_duration(self, self.time - t0, durs["s3_03"])

        # ------------------------------------------------------------------
        # Beat s3_04: Plane 3 (x + 2y + 3z = 14) + Intersection Point (1,2,3)
        # ------------------------------------------------------------------
        t0 = self.time
        plane3 = make_plane_patch(axes, n3, p0, ACCENT_Z)
        eq3_tag = colored_equation("x + 2y + 3z = 14", font_size=30)
        eq3_dot = Dot(color=ACCENT_Z, radius=0.09)
        eq3_row = VGroup(eq3_dot, eq3_tag).arrange(RIGHT, buff=0.18)
        eq3_row.next_to(eq2_row, DOWN, aligned_edge=LEFT, buff=0.35)
        self.add_fixed_in_frame_mobjects(eq3_row)

        inter_pt = Sphere(radius=0.16, resolution=(16, 16)).set_color(PIVOT_GOLD)
        inter_pt.move_to(axes.c2p(1, 2, 3))

        pt_badge = Text("Common Intersection Point", font="Helvetica Neue", font_size=20, weight=BOLD, color=PIVOT_GOLD)
        pt_coords = MathTex("(x, y, z) = (\\,?,\\ ?,\\ ?\\,)", font_size=30, color=TEXT_WHITE)
        pt_group = VGroup(pt_badge, pt_coords).arrange(DOWN, buff=0.14)
        pt_group.next_to(eq3_row, DOWN, buff=0.45).set_x(hud_card.get_center()[0])
        self.add_fixed_in_frame_mobjects(pt_group)

        self.play(Create(plane3), FadeIn(eq3_row), run_time=1.8)
        self.play(GrowFromCenter(inter_pt), FadeIn(pt_group), run_time=1.2)
        self.begin_ambient_camera_rotation(rate=0.22)
        self.wait(3.2)
        self.stop_ambient_camera_rotation()
        pad_to_duration(self, self.time - t0, durs["s3_04"])

        # ------------------------------------------------------------------
        # Beat s3_05: Transition from 3D Geometry to Augmented Matrix
        # ------------------------------------------------------------------
        t0 = self.time
        aug_preview = AugmentedMatrix(
            [[1, 1, 1, 6], [2, 3, 1, 11], [1, 2, 3, 14]],
            col_spacing=0.68,
            row_spacing=0.58,
            aug_gap=0.30,
            font_size=30,
        )
        aug_preview.move_to(hud_card.get_bottom() + UP * 1.15)
        self.add_fixed_in_frame_mobjects(aug_preview)

        self.play(FadeOut(pt_group), FadeIn(aug_preview, shift=UP * 0.25), run_time=1.2)
        self.play(Circumscribe(aug_preview, color=ACCENT_X), run_time=1.0)
        pad_to_duration(self, self.time - t0, durs["s3_05"])

        self.play(
            FadeOut(VGroup(axes, x_lbl, y_lbl, z_lbl, plane1, plane2, plane3, line12, inter_pt)),
            FadeOut(VGroup(header, hud_card, hud_title, eq1_row, eq2_row, eq3_row, aug_preview)),
            run_time=0.6,
        )
