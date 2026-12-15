from manim import *

def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)

def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)

class ArithmeticSeries(Scene):
    """不加 -n：5 段推导全部渲染"""
    def construct(self):
        self.add(head("等差数列求和 · 完整渲染", "Full render / no -n"))
        steps = VGroup(
            MathTex(r"S = 1 + 2 + 3 + \cdots + n", font_size=40, color=BLUE),
            MathTex(r"S = n + (n-1) + \cdots + 1", font_size=40, color=BLUE),
            MathTex(r"2S = (n+1) + (n+1) + \cdots + (n+1)", font_size=36, color=GREEN),
            MathTex(r"2S = n(n+1)", font_size=40, color=GREEN),
            MathTex(r"S = \frac{n(n+1)}{2}", font_size=44, color=YELLOW),
        ).arrange(DOWN, buff=0.42)
        steps.move_to(DOWN * 0.25)
        for s in steps:
            self.play(Write(s), run_time=0.7)
        self.play(FadeIn(foot("不加 -n：5 段推导全部渲染，成片约 6s")), run_time=0.5)
        self.wait(0.8)
