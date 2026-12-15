from manim import *

def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)
def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)

class RateSquish(Scene):
    def construct(self):
        self.add(head("速率曲线：squish_rate_func 时间挤压", "squish_rate_func(smooth, a, b)"))
        labels = ["窗口 0%~30%", "窗口 35%~65%", "窗口 70%~100%"]
        funcs = [squish_rate_func(smooth, 0, 0.3),
                 squish_rate_func(smooth, 0.35, 0.65),
                 squish_rate_func(smooth, 0.7, 1)]
        rows = VGroup(*[Text(l, font="STLiti", font_size=22, color=GREY_A) for l in labels])
        rows.arrange(DOWN, buff=0.9, aligned_edge=LEFT).to_edge(LEFT)
        self.add(rows)
        dots = VGroup(*[Dot(color=c, radius=0.14) for c in (BLUE, GREEN, YELLOW)])
        for d, r in zip(dots, rows):
            d.next_to(r, RIGHT, buff=0.5)
        self.add(dots)
        self.play(*[d.animate(rate_func=f).shift(RIGHT * 7) for d, f in zip(dots, funcs)], run_time=5)
        self.play(FadeIn(foot("同样的 smooth，被挤压到不同时间窗口")), run_time=0.4)
        self.wait(1.2)
