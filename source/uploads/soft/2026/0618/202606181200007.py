from manim import *

def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)

def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)

class GeometricSeries(Scene):
    """-n 3,5：前 2 段灰显(被跳过)，只渲染第 3-5 段"""
    def construct(self):
        self.add(head("等比数列求和 · -n 3,5", "Resume / from 3 to 5"))
        steps = VGroup(
            MathTex(r"S = 1 + q + q^2 + \cdots + q^{n-1}", font_size=38, color=BLUE),
            MathTex(r"qS = q + q^2 + \cdots + q^{n}", font_size=38, color=BLUE),
            MathTex(r"(1-q)S = 1 - q^{n}", font_size=40, color=GREEN),
            MathTex(r"S = \frac{1-q^{n}}{1-q}", font_size=42, color=GREEN),
            MathTex(r"q \neq 1", font_size=40, color=YELLOW),
        ).arrange(DOWN, buff=0.42)
        steps.move_to(DOWN * 0.3)
        # 前 2 段：一次性淡入并置灰（表示被跳过、只对齐状态）
        skipped = VGroup(*[s.copy().set_color(GREY_D) for s in steps[:2]])
        self.play(*[FadeIn(x) for x in skipped], run_time=0.6)
        # 第 3-5 段：逐段渲染（彩色）
        for s in steps[2:]:
            self.play(Write(s), run_time=0.7)
        # 标出被跳过的前两段
        mark = SurroundingRectangle(steps[:2], color=GREY_D, buff=0.12, stroke_width=2)
        skip_txt = Text("跳过 1-2 段（仍执行，不写视频）", font="STLiti", font_size=18,
                        color=GREY_A).next_to(mark, LEFT, buff=0.2).rotate(PI / 2)
        self.play(Create(mark), FadeIn(skip_txt), run_time=0.5)
        self.play(FadeIn(foot("-n 3,5：只渲第 3-5 段，前 2 段灰显对齐状态")), run_time=0.5)
        self.wait(0.8)
