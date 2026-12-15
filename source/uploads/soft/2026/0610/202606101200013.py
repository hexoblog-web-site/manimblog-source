from manim import *

def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)

def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)

class RepeatCycleDemo(Scene):
    def construct(self):
        self.add(head("周期循环 · for 逐段播放", "repeat: for + play"))
        dots = VGroup(*[
            Dot(LEFT * 4 + RIGHT * i * 1.3, radius=0.26, color=BLUE)
            for i in range(7)
        ])
        self.play(FadeIn(dots), run_time=0.6)
        for d in dots:
            self.play(Indicate(d, color=YELLOW), run_time=0.35)
        self.play(FadeIn(foot("把一段动画放进 for，就得到沿队列重复的周期循环")), run_time=0.5)
        self.wait(0.6)
