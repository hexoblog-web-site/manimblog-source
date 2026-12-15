from manim import *

def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)

def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)

class VectorScalar(Scene):
    def construct(self):
        self.add(head("数乘 · 共线向量", "Scalar multiple / collinear"))
        plane = NumberPlane(
            x_range=[-4, 4, 1], y_range=[-3, 3, 1],
            x_length=8, y_length=6,
            background_line_style={"stroke_color": TEAL, "stroke_opacity": 0.4, "stroke_width": 1.5},
        ).shift(DOWN * 0.25)
        O = plane.c2p(0, 0)
        a = Arrow(O, plane.c2p(2, 1), buff=0, color=BLUE, stroke_width=6)
        two_a = Arrow(O, plane.c2p(4, 2), buff=0, color=GREEN, stroke_width=6)
        neg_a = Arrow(O, plane.c2p(-2, -1), buff=0, color=RED, stroke_width=6)
        lab_a = Text("a", font="Consolas", font_size=26, color=BLUE).next_to(plane.c2p(2, 1), UR, buff=0.1)
        lab_2 = Text("2a", font="Consolas", font_size=26, color=GREEN).next_to(plane.c2p(4, 2), UR, buff=0.1)
        lab_n = Text("-a", font="Consolas", font_size=26, color=RED).next_to(plane.c2p(-2, -1), DL, buff=0.1)
        self.play(Create(plane), run_time=0.7)
        self.play(GrowArrow(a), FadeIn(lab_a), run_time=0.8)
        self.play(GrowArrow(two_a), FadeIn(lab_2), run_time=0.8)
        self.play(GrowArrow(neg_a), FadeIn(lab_n), run_time=0.8)
        self.play(FadeIn(foot("数乘只改变长度（或反向），方向仍在同一直线上")), run_time=0.5)
        self.wait(0.8)
