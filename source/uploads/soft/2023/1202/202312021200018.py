from manim import *

CN = "STLiti"
MONO = "Consolas"


class MatrixTransform(Scene):
    """矩阵动画：Transform 按 submobject 插值，get_entries 逐元素控制，Indicate 高亮括号。0.22.1 实测。"""

    def construct(self):
        title = VGroup(
            Text("矩阵动画：", font=CN, font_size=28, color=BLUE),
            Text("Transform", font=MONO, font_size=24, color=BLUE),
        ).arrange(RIGHT, buff=0.15).to_edge(UP, buff=0.4)
        self.play(FadeIn(title), run_time=0.5)

        def cap(cn, mono):
            return VGroup(
                Text(cn, font=CN, font_size=17, color=GOLD),
                Text(mono, font=MONO, font_size=17, color=GOLD),
            ).arrange(RIGHT, buff=0.08).move_to(DOWN * 2.35)

        m = Matrix([[1, 2], [3, 4]])
        self.play(Write(m), run_time=0.8)
        c = cap("数值变换：", "Transform(m, target)")
        self.play(FadeIn(c), run_time=0.4)
        self.wait(0.3)

        target = Matrix([[5, 6], [7, 8]])
        self.play(Transform(m, target), run_time=1.0)
        self.wait(0.3)

        entries = m.get_entries()
        self.play(LaggedStart(*[Indicate(e, color=YELLOW) for e in entries],
                              lag_ratio=0.12), run_time=1.2)
        self.play(Transform(c, cap("逐元素：", "get_entries()[i]")), run_time=0.4)
        self.wait(0.3)

        brackets = m.get_brackets()
        self.play(Indicate(brackets, color=RED), run_time=0.8)
        self.play(Transform(c, cap("括号高亮：", "get_brackets()")), run_time=0.4)
        self.wait(0.3)

        rows = m.get_rows()
        self.play(rows[0].animate.set_color(RED),
                  rows[1].animate.set_color(GREEN), run_time=0.8)
        self.play(Transform(c, cap("按行着色：", "get_rows()[i]")), run_time=0.4)
        self.wait(0.4)

        foot = VGroup(
            Text("实测：", font=CN, font_size=15, color=TEAL),
            Text("Transform", font=MONO, font_size=15, color=TEAL),
            Text(" 按 submobject 对齐插值；", font=CN, font_size=15, color=TEAL),
            Text("get_entries()", font=MONO, font_size=15, color=TEAL),
            Text(" 逐元素控制", font=CN, font_size=15, color=TEAL),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 3.05)
        self.play(FadeIn(foot), run_time=0.5)
        self.wait(1.0)
