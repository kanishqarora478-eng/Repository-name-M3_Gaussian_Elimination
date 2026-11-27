"""
Shared theme, color palette, typography, matrix builders, and timing helpers
for the M3 Gaussian Elimination Manim animation project.
"""

from manim import *

# ---------------------------------------------------------------------------
# Color Palette (Dark Navy Educational Theme)
# ---------------------------------------------------------------------------
BG_NAVY = "#0B1020"
PANEL_BG = "#121A30"
PANEL_BORDER = "#243252"

TEXT_WHITE = "#F4F7FB"
TEXT_MUTED = "#94A3B8"

ACCENT_X = "#22D3EE"      # Cyan for x
ACCENT_Y = "#60A5FA"      # Electric Blue for y
ACCENT_Z = "#FACC15"      # Warm Yellow / Gold for z
PIVOT_GOLD = "#FACC15"    # Pivot highlight
ELIM_CORAL = "#FB7185"    # Eliminated entries / targets
SUCCESS_MINT = "#34D399"  # Verified solution & checkmarks
BAR_SLATE = "#64748B"     # Augmented bar / subtle dividers

XYZ_COLOR_MAP = {
    "x": ACCENT_X,
    "y": ACCENT_Y,
    "z": ACCENT_Z,
}

# Configure global Manim defaults
config.background_color = BG_NAVY


def make_header(scene_num: str, title: str) -> VGroup:
    """Create a clean, unobtrusive top header bar with scene badge and title."""
    badge_text = Text(
        f"SCENE {scene_num}",
        font="Helvetica Neue",
        font_size=18,
        weight=BOLD,
        color=BG_NAVY,
    )
    badge_bg = RoundedRectangle(
        corner_radius=0.12,
        width=badge_text.width + 0.36,
        height=badge_text.height + 0.18,
        fill_color=ACCENT_X,
        fill_opacity=1.0,
        stroke_width=0,
    )
    badge = VGroup(badge_bg, badge_text)
    badge_text.move_to(badge_bg.get_center())

    title_text = Text(
        title,
        font="Helvetica Neue",
        font_size=24,
        weight=SEMIBOLD,
        color=TEXT_WHITE,
    )
    title_text.next_to(badge, RIGHT, buff=0.25)

    course_tag = Text(
        "M3 • Linear Algebra & Calculus",
        font="Helvetica Neue",
        font_size=17,
        color=TEXT_MUTED,
    )

    row = VGroup(badge, title_text)
    row.to_edge(UP, buff=0.28).to_edge(LEFT, buff=0.55)
    course_tag.to_edge(UP, buff=0.35).to_edge(RIGHT, buff=0.55)

    divider = Line(
        LEFT * 6.55,
        RIGHT * 6.55,
        color=PANEL_BORDER,
        stroke_width=1.5,
    )
    divider.next_to(row, DOWN, buff=0.14)
    divider.set_x(0)

    return VGroup(badge, title_text, course_tag, divider)


def colored_equation(tex: str, font_size: int = 40) -> MathTex:
    """Create a MathTex equation with consistent x, y, z color coding."""
    eq = MathTex(
        tex,
        font_size=font_size,
        color=TEXT_WHITE,
        substrings_to_isolate=["x", "y", "z"],
    )
    eq.set_color_by_tex("x", ACCENT_X)
    eq.set_color_by_tex("y", ACCENT_Y)
    eq.set_color_by_tex("z", ACCENT_Z)
    return eq


def make_card(width: float, height: float, stroke_color=PANEL_BORDER, fill_opacity: float = 0.85) -> RoundedRectangle:
    """Create a dark card container with rounded corners."""
    return RoundedRectangle(
        corner_radius=0.18,
        width=width,
        height=height,
        fill_color=PANEL_BG,
        fill_opacity=fill_opacity,
        stroke_color=stroke_color,
        stroke_width=1.8,
    )


class AugmentedMatrix(VGroup):
    """
    A custom 3x4 augmented matrix [A | b] with fixed grid coordinates so individual
    entries can be highlighted, pivoted, and smoothly transformed in-place without
    layout jumps.
    """

    def __init__(
        self,
        values,
        col_spacing: float = 0.95,
        row_spacing: float = 0.78,
        aug_gap: float = 0.42,
        font_size: int = 42,
        show_col_headers: bool = False,
        **kwargs,
    ):
        super().__init__(**kwargs)
        self.values = [list(row) for row in values]
        self.n_rows = len(self.values)
        self.n_cols = len(self.values[0])
        self.col_spacing = col_spacing
        self.row_spacing = row_spacing
        self.aug_gap = aug_gap
        self.font_size = font_size

        # Compute x-positions for columns (vertical bar between col 2 and col 3)
        self.col_xs = []
        for c in range(self.n_cols):
            x = (c - (self.n_cols - 1) / 2.0) * col_spacing
            if c == self.n_cols - 1:
                x += aug_gap * 0.55
            else:
                x -= aug_gap * 0.18
            self.col_xs.append(x)

        self.row_ys = [((self.n_rows - 1) / 2.0 - r) * row_spacing for r in range(self.n_rows)]

        self.entries = []
        self.entry_group = VGroup()
        for r in range(self.n_rows):
            row_mobs = []
            for c in range(self.n_cols):
                m = MathTex(str(self.values[r][c]), font_size=font_size, color=TEXT_WHITE)
                m.move_to([self.col_xs[c], self.row_ys[r], 0])
                row_mobs.append(m)
                self.entry_group.add(m)
            self.entries.append(row_mobs)

        # Vertical augmentation bar
        bar_x = (self.col_xs[-2] + self.col_xs[-1]) / 2.0
        half_h = (self.n_rows * row_spacing) * 0.48
        self.aug_bar = DashedLine(
            start=[bar_x, half_h, 0],
            end=[bar_x, -half_h, 0],
            dash_length=0.10,
            color=BAR_SLATE,
            stroke_width=2.5,
        )

        # Crisp square brackets
        left_x = self.col_xs[0] - col_spacing * 0.52
        right_x = self.col_xs[-1] + col_spacing * 0.52
        tick = 0.18
        bracket_h = half_h + 0.08
        self.left_bracket = VMobject(color=TEXT_WHITE, stroke_width=3.2)
        self.left_bracket.set_points_as_corners([
            [left_x + tick, bracket_h, 0],
            [left_x, bracket_h, 0],
            [left_x, -bracket_h, 0],
            [left_x + tick, -bracket_h, 0],
        ])
        self.right_bracket = VMobject(color=TEXT_WHITE, stroke_width=3.2)
        self.right_bracket.set_points_as_corners([
            [right_x - tick, bracket_h, 0],
            [right_x, bracket_h, 0],
            [right_x, -bracket_h, 0],
            [right_x - tick, -bracket_h, 0],
        ])

        self.add(self.left_bracket, self.right_bracket, self.aug_bar, self.entry_group)

        self.col_headers = None
        if show_col_headers:
            labels = [("x", ACCENT_X), ("y", ACCENT_Y), ("z", ACCENT_Z), ("b", TEXT_MUTED)]
            hdr_group = VGroup()
            top_y = bracket_h + 0.30
            for c, (lbl, col) in enumerate(labels):
                t = MathTex(lbl, font_size=28, color=col)
                t.move_to([self.col_xs[c], top_y, 0])
                hdr_group.add(t)
            self.col_headers = hdr_group
            self.add(hdr_group)

    def get_entry(self, r: int, c: int) -> MathTex:
        return self.entries[r][c]

    def get_row(self, r: int) -> VGroup:
        return VGroup(*self.entries[r])

    def get_entry_pos(self, r: int, c: int):
        return self.entries[r][c].get_center()

    def make_pivot_glow(self, r: int, c: int) -> VGroup:
        """Return a glowing golden highlight around entry (r, c)."""
        target = self.entries[r][c]
        outer = RoundedRectangle(
            corner_radius=0.10,
            width=0.62,
            height=0.54,
            stroke_color=PIVOT_GOLD,
            stroke_width=2.5,
            stroke_opacity=0.38,
            fill_color=PIVOT_GOLD,
            fill_opacity=0.14,
        ).move_to(target.get_center())
        inner = RoundedRectangle(
            corner_radius=0.08,
            width=0.52,
            height=0.44,
            stroke_color=PIVOT_GOLD,
            stroke_width=2.6,
            fill_opacity=0.0,
        ).move_to(target.get_center())
        return VGroup(outer, inner)

    def make_target_box(self, r: int, c: int, color=ELIM_CORAL) -> RoundedRectangle:
        """Return a crisp highlight box around a target entry to eliminate."""
        return RoundedRectangle(
            corner_radius=0.08,
            width=0.52,
            height=0.44,
            stroke_color=color,
            stroke_width=2.6,
            fill_color=color,
            fill_opacity=0.14,
        ).move_to(self.entries[r][c].get_center())

    def replace_entry_mob(self, r: int, c: int, new_val, color=TEXT_WHITE) -> MathTex:
        """Build a replacement MathTex positioned at (r, c) without modifying scene yet."""
        new_mob = MathTex(str(new_val), font_size=self.font_size, color=color)
        new_mob.move_to(self.entries[r][c].get_center())
        return new_mob

    def make_row_arrow(
        self,
        r_from: int,
        r_to: int,
        label_tex: str,
        side: str = "left",
        color=ACCENT_X,
    ) -> VGroup:
        """Create a curved arrow from row r_from to row r_to with an operation label."""
        if side == "left":
            x_anchor = self.left_bracket.get_left()[0] - 0.16
            angle = 0.65 if r_to > r_from else -0.65
            label_dir = LEFT
        else:
            x_anchor = self.right_bracket.get_right()[0] + 0.16
            angle = -0.65 if r_to > r_from else 0.65
            label_dir = RIGHT

        start = [x_anchor, self.entries[r_from][0].get_center()[1], 0]
        end = [x_anchor, self.entries[r_to][0].get_center()[1], 0]
        arrow = CurvedArrow(
            start,
            end,
            angle=angle,
            color=color,
            stroke_width=3.0,
            tip_length=0.18,
        )
        label = MathTex(label_tex, font_size=28, color=color)
        label.next_to(arrow, label_dir, buff=0.18)
        return VGroup(arrow, label)


def pad_to_duration(scene: Scene, elapsed: float, target: float):
    """Wait just enough to match the target audio duration for a beat/scene."""
    rem = target - elapsed
    if rem > 0.05:
        scene.wait(rem)
