"""
Scene 1: Hook / Real-World Context (Target ~35-40 seconds)
Presents a 3-unknown computer-lab bundle puzzle, forms three interconnected
equations, illustrates why ad-hoc substitution gets tangled, and introduces
Gaussian Elimination.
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
    colored_equation,
    make_card,
    make_header,
    pad_to_duration,
)

TIMINGS_PATH = Path(__file__).resolve().parent.parent / "Assets" / "audio" / "timings.json"


def load_timings():
    if TIMINGS_PATH.exists():
        data = json.loads(TIMINGS_PATH.read_text())
        if "scene_1" in data:
            return {seg["id"]: seg["slot_duration"] for seg in data["scene_1"]["segments"]}
    return {"s1_01": 8.0, "s1_02": 9.0, "s1_03": 7.5, "s1_04": 7.5, "s1_05": 5.0}


class Scene1Hook(Scene):
    def construct(self):
        durs = load_timings()
        header = make_header("01", "The Puzzle of Three Unknowns")
        self.play(FadeIn(header, shift=DOWN * 0.15), run_time=0.7)

        # ------------------------------------------------------------------
        # Beat s1_01: Introduce 3 unknown quantities x, y, z
        # ------------------------------------------------------------------
        t0 = self.time
        specs = [
            ("x", "Processor Unit", ACCENT_X),
            ("y", "Memory Module", ACCENT_Y),
            ("z", "Storage Drive", ACCENT_Z),
        ]
        cards = VGroup()
        for sym, label_str, col in specs:
            card = make_card(3.4, 2.35, stroke_color=col)
            var_mob = MathTex(sym, font_size=64, color=col)
            q_badge = MathTex("=\\ ?", font_size=38, color=TEXT_WHITE).next_to(var_mob, RIGHT, buff=0.14)
            top_row = VGroup(var_mob, q_badge).move_to(card.get_center() + UP * 0.25)
            lbl = Text(label_str, font="Helvetica Neue", font_size=22, color=TEXT_MUTED)
            lbl.move_to(card.get_center() + DOWN * 0.62)
            cards.add(VGroup(card, top_row, lbl))

        cards.arrange(RIGHT, buff=0.55).move_to(ORIGIN + DOWN * 0.1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.25) for c in cards], lag_ratio=0.22), run_time=1.8)
        self.play(Indicate(cards[0][1], color=ACCENT_X), Indicate(cards[1][1], color=ACCENT_Y), Indicate(cards[2][1], color=ACCENT_Z), run_time=1.0)
        pad_to_duration(self, self.time - t0 + 0.7, durs["s1_01"])

        # ------------------------------------------------------------------
        # Beat s1_02: Show 3 lab bundles -> 3 simultaneous equations
        # ------------------------------------------------------------------
        t0 = self.time
        self.play(cards.animate.scale(0.68).to_edge(LEFT, buff=0.65).shift(UP * 0.1), run_time=0.9)

        bundle_labels = VGroup(
            Text("Bundle 1:", font="Helvetica Neue", font_size=24, color=TEXT_MUTED),
            Text("Bundle 2:", font="Helvetica Neue", font_size=24, color=TEXT_MUTED),
            Text("Bundle 3:", font="Helvetica Neue", font_size=24, color=TEXT_MUTED),
        )
        eqs = VGroup(
            colored_equation("x + y + z = 6", font_size=44),
            colored_equation("2x + 3y + z = 11", font_size=44),
            colored_equation("x + 2y + 3z = 14", font_size=44),
        )

        rows = VGroup()
        for b_lbl, eq in zip(bundle_labels, eqs):
            b_lbl.next_to(eq, LEFT, buff=0.35)
            rows.add(VGroup(b_lbl, eq))

        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.52)
        rows.next_to(cards, RIGHT, buff=0.85).shift(UP * 0.1)

        eq_panel = make_card(7.3, 3.6, stroke_color=PANEL_BORDER, fill_opacity=0.65)
        eq_panel.move_to(rows.get_center())

        self.play(FadeIn(eq_panel), run_time=0.4)
        for row in rows:
            self.play(FadeIn(row[0]), Write(row[1]), run_time=1.35)
        pad_to_duration(self, self.time - t0, durs["s1_02"])

        # ------------------------------------------------------------------
        # Beat s1_03: The Core Question
        # ------------------------------------------------------------------
        t0 = self.time
        brace = Brace(eqs, LEFT, color=ACCENT_X)
        question_box = make_card(11.6, 1.05, stroke_color=PIVOT_GOLD, fill_opacity=0.9)
        question_text = Text(
            "How can we find 3 unknown values from 3 interconnected equations?",
            font="Helvetica Neue",
            font_size=25,
            weight=SEMIBOLD,
            color=PIVOT_GOLD,
        ).move_to(question_box.get_center())
        q_group = VGroup(question_box, question_text).to_edge(DOWN, buff=0.42)

        self.play(FadeOut(bundle_labels), run_time=0.4)
        self.play(GrowFromCenter(brace), FadeIn(q_group, shift=UP * 0.2), run_time=1.1)
        self.play(Circumscribe(eqs, color=PIVOT_GOLD, time_width=0.6), run_time=1.2)
        pad_to_duration(self, self.time - t0, durs["s1_03"])

        # ------------------------------------------------------------------
        # Beat s1_04: Why individual substitution gets complicated
        # ------------------------------------------------------------------
        t0 = self.time
        self.play(FadeOut(cards), FadeOut(brace), FadeOut(q_group), run_time=0.5)
        self.play(VGroup(eq_panel, eqs).animate.to_edge(LEFT, buff=0.55), run_time=0.7)

        tangle_card = make_card(5.4, 3.6, stroke_color=ELIM_CORAL, fill_opacity=0.75)
        tangle_card.to_edge(RIGHT, buff=0.55).shift(UP * 0.1)
        tangle_title = Text("Ad-Hoc Substitution?", font="Helvetica Neue", font_size=24, weight=BOLD, color=ELIM_CORAL)
        tangle_title.move_to(tangle_card.get_top() + DOWN * 0.42)

        messy_1 = MathTex(r"z = 6 - x - y", font_size=30, color=TEXT_WHITE)
        messy_2 = MathTex(r"2x + 3y + (6 - x - y) = 11", font_size=28, color=TEXT_WHITE)
        messy_3 = MathTex(r"x + 2y + 3(6 - x - y) = 14", font_size=28, color=TEXT_WHITE)
        messy_4 = Text("100 variables  ->  Chaos!", font="Helvetica Neue", font_size=23, weight=SEMIBOLD, color=ELIM_CORAL)
        messy_group = VGroup(messy_1, messy_2, messy_3, messy_4).arrange(DOWN, buff=0.28)
        messy_group.move_to(tangle_card.get_center() + DOWN * 0.15)

        self.play(FadeIn(tangle_card), Write(tangle_title), run_time=0.6)
        self.play(Write(messy_1), run_time=0.8)
        self.play(Write(messy_2), Write(messy_3), run_time=1.1)
        self.play(FadeIn(messy_4, scale=1.08), run_time=0.7)
        pad_to_duration(self, self.time - t0, durs["s1_04"])

        # ------------------------------------------------------------------
        # Beat s1_05: Transition to Gaussian Elimination
        # ------------------------------------------------------------------
        t0 = self.time
        self.play(
            FadeOut(tangle_card),
            FadeOut(tangle_title),
            FadeOut(messy_group),
            FadeOut(eq_panel),
            FadeOut(eqs),
            run_time=0.6,
        )

        hero_box = make_card(9.2, 2.3, stroke_color=ACCENT_X, fill_opacity=0.92)
        hero_title = Text("GAUSSIAN ELIMINATION", font="Helvetica Neue", font_size=44, weight=BOLD, color=ACCENT_X)
        hero_sub = Text(
            "A clean, systematic algorithm for any linear system",
            font="Helvetica Neue",
            font_size=24,
            color=TEXT_WHITE,
        )
        VGroup(hero_title, hero_sub).arrange(DOWN, buff=0.28).move_to(hero_box.get_center())
        hero = VGroup(hero_box, hero_title, hero_sub).move_to(ORIGIN)

        self.play(FadeIn(hero, scale=0.92), run_time=0.9)
        self.play(Indicate(hero_title, color=PIVOT_GOLD), run_time=0.8)
        pad_to_duration(self, self.time - t0, durs["s1_05"])
        self.play(FadeOut(hero), FadeOut(header), run_time=0.5)
