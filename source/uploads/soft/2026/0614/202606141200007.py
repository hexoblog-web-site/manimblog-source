from manim import *

def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)

def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)

class VectorAddition(Scene):
    def construct(self):
        self.add(head("向量加法 · 平行四边形法则", "Vector addition / parallelogram"))
        plane = NumberPlane(
            x_range=[-3, 6, 1], y_range=[-2, 5, 1],
            x_length=9, y_length=7,
            background_line_style={"stroke_color": TEAL, "stroke_opacity": 0.35, "stroke_width": 1.2},
        ).shift(DOWN * 0.2)
        O = plane.c2p(0, 0)
        A = plane.c2p(3, 1)
        B = plane.c2p(1, 3)
        C = plane.c2p(4, 4)
        a = Arrow(O, A, buff=0, color=BLUE, stroke_width=6)
        b = Arrow(O, B, buff=0, color=GREEN, stroke_width=6)
        a2 = Arrow(B, C, buff=0, color=BLUE, stroke_width=3)
        b2 = Arrow(A, C, buff=0, color=GREEN, stroke_width=3)
        res = Arrow(O, C, buff=0, color=YELLOW, stroke_width=7)
        lab_a = Text("a", font="Consolas", font_size=26, color=BLUE).next_to(plane.c2p(1.6, 0.4), DOWN)
        lab_b = Text("b", font="Consolas", font_size=26, color=GREEN).next_to(plane.c2p(0.4, 1.6), LEFT)
        lab_r = Text("a+b", font="Consolas", font_size=26, color=YELLOW).next_to(plane.c2p(2.6, 2.7), RIGHT)
        self.play(Create(plane), run_time=0.7)
        self.play(GrowArrow(a), FadeIn(lab_a), GrowArrow(b), FadeIn(lab_b), run_time=1.2)
        self.play(Create(a2), Create(b2), run_time=0.8)
        self.play(GrowArrow(res), FadeIn(lab_r), run_time=1.0)
        self.play(FadeIn(foot("把 b 平移到 a 的终点，起点到新终点就是 a + b = (4, 4)")), run_time=0.5)
        self.wait(0.8)
