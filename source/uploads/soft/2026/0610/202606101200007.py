from manim import *

def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)

def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)

class SuccessionDemo(Scene):
    def construct(self):
        self.add(head("顺序串联 · Succession", "chain: Succession"))
        shapes = VGroup(
            Circle(color=BLUE), Square(color=GREEN),
            Triangle(color=RED), Star(n=5, color=YELLOW),
        ).arrange(RIGHT, buff=0.7).scale(0.65)
        anims = [Create(s) for s in shapes]
        self.play(Succession(*anims, lag_ratio=0.0), run_time=3.2)
        self.play(FadeIn(foot("Succession 让动画一个接一个播放，前一段结束下一段才开始")), run_time=0.5)
        self.wait(0.8)
