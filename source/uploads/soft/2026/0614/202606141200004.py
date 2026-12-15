from manim import *

def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)

def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)

class VectorCoord(Scene):
    def construct(self):
        self.add(head("向量的坐标表示", "Vector / coordinate"))
        plane = NumberPlane(
            x_range=[-4, 4, 1], y_range=[-3, 3, 1],
            x_length=8, y_length=6,
            background_line_style={"stroke_color": TEAL, "stroke_opacity": 0.4, "stroke_width": 1.5},
        ).shift(DOWN * 0.25)
        O = plane.c2p(0, 0)
        P = plane.c2p(3, 2)
        dot = Dot(O, color=WHITE, radius=0.08)
        arrow = Arrow(O, P, buff=0, color=YELLOW, stroke_width=6)
        ptxt = Text("(3, 2)", font="Consolas", font_size=24, color=YELLOW).next_to(P, UR, buff=0.15)
        otxt = Text("O", font="Consolas", font_size=22).next_to(O, DL, buff=0.15)
        self.play(Create(plane), run_time=0.8)
        self.play(FadeIn(dot), FadeIn(otxt), GrowArrow(arrow), FadeIn(ptxt), run_time=1.0)
        self.play(FadeIn(foot("向量 a = (3, 2)：从原点指向点 (3, 2) 的有向线段")), run_time=0.5)
        self.wait(0.8)
