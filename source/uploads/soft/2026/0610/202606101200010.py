from manim import *

def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)

def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)

class LaggedStartDemo(Scene):
    def construct(self):
        self.add(head("错位串联 · LaggedStart", "stagger: LaggedStart"))
        dots = VGroup(*[
            Dot(LEFT * 4 + RIGHT * i * 1.15, radius=0.28,
                color=[BLUE, GREEN, RED, YELLOW, TEAL, MAROON, PURPLE][i])
            for i in range(7)
        ])
        self.play(LaggedStart(*[GrowFromCenter(d) for d in dots],
                              lag_ratio=0.22), run_time=3.0)
        self.play(FadeIn(foot("LaggedStart 让动画错峰启动，间隔 lag_ratio 依次叠加")), run_time=0.5)
        self.wait(0.8)
