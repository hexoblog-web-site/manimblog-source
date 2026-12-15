from manim import *

def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)

def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)

class ForTransformCycle(Scene):
    def construct(self):
        self.add(head("循环串联 · for + Transform", "loop: for + Transform"))
        shapes = [Circle(color=BLUE), Square(color=GREEN),
                  Triangle(color=RED), Circle(color=BLUE)]
        cur = shapes[0]
        self.play(Create(cur), run_time=0.6)
        for nxt in shapes[1:]:
            self.play(Transform(cur, nxt), run_time=0.9)
        self.play(FadeIn(foot("每次 Transform 接在前一次之后，串成一个闭环")), run_time=0.5)
        self.wait(0.8)
