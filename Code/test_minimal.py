"""
Minimal test scene for LaTeX rendering verification.
"""

from manim import *

class TestScene(Scene):
    def construct(self):
        # Title
        title = Text("Gaussian Elimination", font_size=48)
        self.play(FadeIn(title, shift=UP))
        self.wait(0.5)
        # Equation
        eq = MathTex(r"x + y + z = 6", font_size=48)
        eq.next_to(title, DOWN, buff=0.5)
        self.play(Write(eq))
        self.wait(0.5)
        # Augmented matrix 3x4
        mat = Matrix([
            ["x", "+", "y", "+", "z", "=", "6"],
            ["2x", "+", "3y", "+", "z", "=", "11"],
            ["x", "+", "2y", "+", "3z", "=", "14"],
        ], h_buff=0.8, v_buff=0.6)
        mat.scale(0.7)
        mat.next_to(eq, DOWN, buff=0.7)
        self.play(Create(mat))
        self.wait(1)
        self.play(FadeOut(VGroup(title, eq, mat)))
