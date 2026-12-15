from manim import *

def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)

def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)

class VectorDot(Scene):
    def construct(self):
        self.add(head("数量积 · 模长与夹角", "Dot product / magnitude & angle"))
        plane = NumberPlane(
            x_range=[-3, 6, 1], y_range=[-3, 4, 1],
            x_length=9, y_length=7,
            background_line_style={"stroke_color": TEAL, "stroke_opacity": 0.35, "stroke_width": 1.2},
        ).shift(DOWN * 0.2)
        O = plane.c2p(0, 0)
        A = plane.c2p(4, 0)
        B = plane.c2p(2, 3)
        a = Arrow(O, A, buff=0, color=BLUE, stroke_width=6)
        b = Arrow(O, B, buff=0, color=GREEN, stroke_width=6)
        arc = Arc(radius=0.9, start_angle=0, angle=np.arctan2(3, 2),
                  arc_center=O, color=RED, stroke_width=4)
        theta = MathTex(r"\theta", color=RED, font_size=30).move_to(O + np.array([1.15, 0.45, 0]))
        lab_a = Text("a = (4, 0)", font="Consolas", font_size=23, color=BLUE).next_to(A, DOWN)
        lab_b = Text("b = (2, 3)", font="Consolas", font_size=23, color=GREEN).next_to(plane.c2p(1.0, 1.6), RIGHT)
        formula = MathTex(r"a\cdot b = |a||b|\cos\theta = 8", font_size=30, color=YELLOW)
        formula.to_edge(DOWN, buff=0.9)
        self.play(Create(plane), run_time=0.7)
        self.play(GrowArrow(a), FadeIn(lab_a), GrowArrow(b), FadeIn(lab_b), run_time=1.1)
        self.play(Create(arc), FadeIn(theta), run_time=0.6)
        self.play(FadeIn(formula), run_time=0.6)
        self.play(FadeIn(foot("数量积 = 两向量模长 × 夹角余弦，结果是一个数")), run_time=0.5)
        self.wait(0.8)
