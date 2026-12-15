from manim import *

def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)

def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)

class BinomialTheorem(Scene):
    """-n 3：前 2 段灰显跳过，只写起点，从第 3 段渲到结尾"""
    def construct(self):
        self.add(head("二项式定理 · -n 3", "Resume / from 3 to end"))
        steps = VGroup(
            MathTex(r"(a+b)^2", font_size=42, color=BLUE),
            MathTex(r"= a^2 + 2ab + b^2", font_size=42, color=BLUE),
            MathTex(r"(a+b)^3", font_size=42, color=GREEN),
            MathTex(r"= a^3 + 3a^2b + 3ab^2 + b^3", font_size=38, color=GREEN),
            MathTex(r"= \sum_{k=0}^{3} C_3^k a^{3-k} b^k", font_size=38, color=YELLOW),
        ).arrange(DOWN, buff=0.42)
        steps.move_to(DOWN * 0.3)
        # 前 2 段：淡入并置灰（被跳过）
        skipped = VGroup(*[s.copy().set_color(GREY_D) for s in steps[:2]])
        self.play(*[FadeIn(x) for x in skipped], run_time=0.6)
        # 第 3 段到结尾：逐段渲染
        for s in steps[2:]:
            self.play(Write(s), run_time=0.7)
        # 标注"从 3 到结尾"
        mark = SurroundingRectangle(steps[2:], color=GREEN, buff=0.12, stroke_width=3)
        self.play(Create(mark), run_time=0.5)
        self.play(FadeIn(foot("-n 3：只写起点，从第 3 段一直渲到结尾")), run_time=0.5)
        self.wait(0.8)
