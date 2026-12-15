from manim import *

CN = "STLiti"
MONO = "Consolas"

DATA = [[1, 2, 3], [4, 5, 6]]


class MatrixParts(Scene):
    """矩阵 = 元素 + 括号 + 可选背景；元素本身是 MathTex。"""

    def construct(self):
        title = VGroup(
            Text("Matrix", font=MONO, font_size=32, color=BLUE_B),
            Text(" 由三部分组成", font=CN, font_size=30, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16)
        title.to_edge(UP, buff=0.3)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        m = Matrix(DATA, h_buff=1.5, v_buff=1.0)
        m.scale(1.45).move_to(UP * 0.75)
        self.play(Create(m), run_time=1.3)
        self.wait(0.4)

        # 1) 元素：6 个 MathTex
        ent = m.get_entries()
        ent.set_color(YELLOW)
        n1 = VGroup(
            Text("元素", font=CN, font_size=22, color=YELLOW),
            Text("get_entries()", font=MONO, font_size=20, color=YELLOW),
            Text("6 个", font=CN, font_size=20, color=YELLOW),
        ).arrange(RIGHT, buff=0.12)
        n1.next_to(m, DOWN, buff=0.55)
        self.play(*[e.animate.set_color(YELLOW) for e in ent], run_time=0.5)
        self.play(FadeIn(n1, shift=UP * 0.15), run_time=0.6)
        self.wait(0.8)

        # 2) 括号：VGroup 两个
        br = m.get_brackets()
        n2 = VGroup(
            Text("括号", font=CN, font_size=22, color=TEAL),
            Text("get_brackets()", font=MONO, font_size=20, color=TEAL),
            Text("2 个", font=CN, font_size=20, color=TEAL),
        ).arrange(RIGHT, buff=0.12)
        n2.next_to(m, DOWN, buff=0.55)
        self.play(ReplacementTransform(n1, n2), run_time=0.5)
        self.play(*[b.animate.set_color(TEAL) for b in br], run_time=0.7)
        self.wait(0.8)

        # 3) 背景：默认没有
        n3 = VGroup(
            Text("背景", font=CN, font_size=22, color=GREY_A),
            Text("include_background_rectangle", font=MONO, font_size=19, color=GREY_A),
            Text("默认关闭", font=CN, font_size=19, color=GREY_A),
        ).arrange(RIGHT, buff=0.12)
        n3.next_to(m, DOWN, buff=0.55)
        self.play(ReplacementTransform(n2, n3), run_time=0.5)
        self.wait(1.0)

        # 元素到底是什么：一个 MathTex
        tip = VGroup(
            Text("每个元素是一个 ", font=CN, font_size=21, color=WHITE),
            Text("MathTex", font=MONO, font_size=21, color=RED),
            Text("，所以给元素上色 = 给 MathTex 上色", font=CN, font_size=21, color=WHITE),
        ).arrange(RIGHT, buff=0.04)
        tip.move_to(DOWN * 2.25)
        code = Text("type(m.get_entries()[0])  ->  MathTex", font=MONO,
                    font_size=19, color=RED)
        code.next_to(tip, DOWN, buff=0.3)
        self.play(FadeOut(n3), run_time=0.35)
        self.play(FadeIn(tip, shift=UP * 0.1), run_time=0.6)
        self.play(FadeIn(code, shift=UP * 0.1), run_time=0.5)
        self.wait(2.4)
