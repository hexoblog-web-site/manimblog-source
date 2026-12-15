from manim import *

CN = "STLiti"
MONO = "Consolas"


class FormulaLayout(Scene):
    """综合：substrings_to_isolate 子串隔离 + 多行排列对齐。"""

    def construct(self):
        title = VGroup(
            Text("子串隔离与多行排版", font=CN, font_size=32, color=BLUE_B),
            Text("  substrings_to_isolate", font=MONO, font_size=20, color=BLUE_B),
        ).arrange(RIGHT, buff=0.1).to_edge(UP, buff=0.4)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        # 左：子串隔离，len 仍为 1，但能取到 x/y
        iso = MathTex(r"z=\sqrt{x^2+y^2}",
                      substrings_to_isolate=["x", "y"], font_size=42).move_to(LEFT * 3.3 + UP * 1.3)
        self.play(FadeIn(iso), run_time=0.8)
        px = iso.get_part_by_tex("x")
        py = iso.get_part_by_tex("y")
        self.play(Indicate(px, color=YELLOW), Indicate(py, color=TEAL), run_time=1.0)
        iso_note = VGroup(
            Text("顶层 len=1，但能取到 x、y", font=CN, font_size=18, color=GREY_B),
            VGroup(
                Text("get_part_by_tex ", font=MONO, font_size=15, color=BLUE),
                Text("可用", font=CN, font_size=16, color=BLUE),
            ).arrange(RIGHT, buff=0.06),
        ).arrange(DOWN, buff=0.08).next_to(iso, DOWN, buff=0.35)
        self.play(FadeIn(iso_note), run_time=0.5)

        # 右：多行公式用 arrange 对齐
        r1 = MathTex(r"a^2 + b^2", "=", r"c^2", font_size=38)
        r2 = MathTex(r"x = ", r"\frac{-b \pm \sqrt{b^2-4ac}}{2a}", font_size=38)
        r3 = MathTex(r"\sum_{i=1}^{n}", "i", "=", r"\frac{n(n+1)}{2}", font_size=38)
        block = VGroup(r1, r2, r3).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        block.move_to(RIGHT * 3.3 + UP * 0.9)
        self.play(LaggedStart(*[FadeIn(r, shift=LEFT * 0.15) for r in block], lag_ratio=0.3),
                  run_time=1.2)
        b_note = VGroup(
            Text("多行：逐行 MathTex", font=CN, font_size=18, color=GREY_B),
            Text(".arrange(DOWN, aligned_edge=LEFT)", font=MONO, font_size=15, color=MAROON),
        ).arrange(DOWN, buff=0.08).next_to(block, DOWN, buff=0.35)
        self.play(FadeIn(b_note), run_time=0.5)

        tip = VGroup(
            Text("中文用 ", font=CN, font_size=18, color=GREY_B),
            Text("STLiti", font=MONO, font_size=16, color=BLUE),
            Text("，代码用 ", font=CN, font_size=18, color=GREY_B),
            Text("Consolas", font=MONO, font_size=16, color=BLUE),
            Text("，混排用 VGroup.arrange(RIGHT)", font=CN, font_size=18, color=GREY_B),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 3.5)
        self.play(FadeIn(tip), run_time=0.5)
        self.wait(2.5)
