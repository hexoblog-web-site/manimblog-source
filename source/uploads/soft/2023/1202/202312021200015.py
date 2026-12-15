from manim import *

CN = "STLiti"
MONO = "Consolas"


class MatrixMobject(Scene):
    """MobjectMatrix：任意 Mobject 当元素；中文元素走 element_to_mobject=Text(STLiti)。0.22.1 实测。"""

    def construct(self):
        title = VGroup(
            Text("自定义元素：", font=CN, font_size=28, color=BLUE),
            Text("MobjectMatrix", font=MONO, font_size=22, color=BLUE),
        ).arrange(RIGHT, buff=0.15).to_edge(UP, buff=0.4)
        self.play(FadeIn(title), run_time=0.5)

        sub = VGroup(
            Text("元素可以是 ", font=CN, font_size=17),
            Text("MathTex", font=MONO, font_size=17, color=TEAL),
            Text(" / 图形 / ", font=CN, font_size=17),
            Text("Text", font=MONO, font_size=17, color=TEAL),
        ).arrange(RIGHT, buff=0.05).next_to(title, DOWN, buff=0.2)
        self.play(FadeIn(sub), run_time=0.4)

        shapes = [
            [Circle(color=BLUE, fill_opacity=0.3), Square(color=YELLOW, fill_opacity=0.3)],
            [Triangle(color=GREEN, fill_opacity=0.3), Star(5, color=RED, fill_opacity=0.3)],
        ]
        mm = MobjectMatrix(shapes).scale(0.75)
        self.play(FadeIn(mm), run_time=0.9)

        def cap(cn, mono):
            return VGroup(
                Text(cn, font=CN, font_size=17, color=GOLD),
                Text(mono, font=MONO, font_size=17, color=GOLD),
            ).arrange(RIGHT, buff=0.08).move_to(DOWN * 2.35)

        c = cap("图形矩阵：", "MobjectMatrix")
        self.play(FadeIn(c), run_time=0.4)
        self.wait(0.5)

        cn_data = [["甲", "乙"], ["丙", "丁"]]
        tm = Matrix(
            cn_data, element_to_mobject=lambda s: Text(s, font=CN, font_size=30)
        )
        self.play(Transform(mm, tm),
                  Transform(c, cap("中文元素：", "element_to_mobject=Text(STLiti)")),
                  run_time=1.0)
        self.wait(0.5)

        foot = VGroup(
            Text("实测：", font=CN, font_size=15, color=TEAL),
            Text("Matrix", font=MONO, font_size=15, color=TEAL),
            Text(" 传中文触发 LaTeX Unicode 错；", font=CN, font_size=15, color=TEAL),
            Text("MobjectMatrix", font=MONO, font_size=15, color=TEAL),
            Text(" 不碰 LaTeX", font=CN, font_size=15, color=TEAL),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 3.05)
        self.play(FadeIn(foot), run_time=0.5)
        self.wait(1.0)
