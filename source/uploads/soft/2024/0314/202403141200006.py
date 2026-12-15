from manim import *

CN = "STLiti"
MONO = "Consolas"


class FormulaSplit(Scene):
    """拆分公式：整段传参分成独立部分，默认单串按字符取不到。"""

    def construct(self):
        title = VGroup(
            Text("拆分公式才能取到每一段", font=CN, font_size=32, color=BLUE_B),
            Text("  get_part_by_tex", font=MONO, font_size=20, color=BLUE_B),
        ).arrange(RIGHT, buff=0.1).to_edge(UP, buff=0.4)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        # 上：单串——取不到
        one = MathTex(r"z=\sqrt{x^2+y^2}", font_size=44).shift(UP * 1.5)
        one_lab = VGroup(
            Text("单串：", font=CN, font_size=24, color=GREY_B),
            Text("len=1", font=MONO, font_size=20, color=GREY_B),
            Text("，取 x 返回 None", font=CN, font_size=22, color=RED),
        ).arrange(RIGHT, buff=0.15).next_to(one, DOWN, buff=0.25)
        self.play(FadeIn(one), FadeIn(one_lab), run_time=0.8)

        # 下：多段拆分——6 段
        multi = MathTex("y", "=a", "x", "^2+b", "x", "+c", font_size=44).shift(DOWN * 0.9)
        self.play(FadeIn(multi), run_time=0.8)

        parts = "  ".join("[" + p.tex_string + "]" for p in multi.submobjects)
        part_lab = Text(parts, font=MONO, font_size=18, color=BLUE).next_to(multi, DOWN, buff=0.3)
        self.play(FadeIn(part_lab), run_time=0.6)

        # 高亮两个 x
        xs = [p for p in multi.submobjects if p.tex_string == "x"]
        self.play(
            LaggedStart(*[Indicate(x, color=YELLOW) for x in xs], lag_ratio=0.35),
            run_time=1.2,
        )
        tip = VGroup(
            Text("两个 x 是独立的一段：", font=CN, font_size=18, color=GREY_B),
            Text("get_parts_by_tex('x')", font=MONO, font_size=16, color=MAROON),
            Text(" 在 0.22.1 已不存在", font=CN, font_size=18, color=RED),
        ).arrange(RIGHT, buff=0.12).move_to(DOWN * 3.45)
        self.play(FadeIn(tip), run_time=0.5)
        self.wait(2.0)
