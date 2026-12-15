from manim import *

CN = "STLiti"
MONO = "Consolas"

DATA = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]


class ColumnRowColors(Scene):
    """整列、整行上色：一个颜色对一个列/行，顺序从左上开始。"""

    def construct(self):
        title = VGroup(
            Text("set_column_colors", font=MONO, font_size=30, color=BLUE_B),
            Text(" / ", font=MONO, font_size=30, color=GREY_B),
            Text("set_row_colors", font=MONO, font_size=30, color=BLUE_B),
        ).arrange(RIGHT, buff=0.1)
        title.to_edge(UP, buff=0.3)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        m = Matrix(DATA, h_buff=1.55, v_buff=1.0)
        m.scale(1.38).move_to(UP * 0.9)
        ent = m.get_entries()
        self.play(Create(m), run_time=1.2)
        self.wait(0.3)

        def col(i):
            return [ent[r * 3 + i] for r in range(3)]

        def row(i):
            return [ent[i * 3 + c] for c in range(3)]

        # 列：一个颜色一列
        n1 = VGroup(
            Text("set_column_colors", font=MONO, font_size=21, color=RED),
            Text("(RED, GREEN, BLUE)", font=MONO, font_size=21, color=GREY_A),
        ).arrange(RIGHT, buff=0.08)
        n1.next_to(m, DOWN, buff=0.55)
        self.play(FadeIn(n1, shift=UP * 0.12), run_time=0.5)
        for i, c in enumerate((RED, GREEN, BLUE)):
            self.play(*[e.animate.set_color(c) for e in col(i)], run_time=0.55)
        self.wait(0.9)

        # 行：重置再一行一行
        n2 = VGroup(
            Text("set_row_colors", font=MONO, font_size=21, color=TEAL),
            Text("(RED, GREEN, BLUE)", font=MONO, font_size=21, color=GREY_A),
        ).arrange(RIGHT, buff=0.08)
        n2.next_to(m, DOWN, buff=0.55)
        self.play(FadeOut(n1), run_time=0.3)
        self.play(*[e.animate.set_color(WHITE) for e in ent], run_time=0.45)
        self.play(FadeIn(n2, shift=UP * 0.12), run_time=0.45)
        for i, c in enumerate((RED, GREEN, BLUE)):
            self.play(*[e.animate.set_color(c) for e in row(i)], run_time=0.55)
        self.wait(0.8)

        # 数量不对：不报错
        self.play(FadeOut(n2), run_time=0.3)
        self.play(*[e.animate.set_color(WHITE) for e in ent], run_time=0.4)

        n3 = VGroup(
            Text("只给 1 个颜色", font=CN, font_size=20, color=YELLOW),
            Text("set_row_colors(RED)", font=MONO, font_size=20, color=YELLOW),
        ).arrange(RIGHT, buff=0.18)
        n3.next_to(m, DOWN, buff=0.55)
        self.play(FadeIn(n3, shift=UP * 0.12), run_time=0.45)
        self.play(*[e.animate.set_color(RED) for e in row(0)], run_time=0.55)
        self.wait(0.6)

        n4 = VGroup(
            Text("多给不补、少给不报错 —— 后面的行保持原色", font=CN, font_size=21, color=GREY_A),
        )
        n4.next_to(n3, DOWN, buff=0.32)
        self.play(FadeIn(n4, shift=UP * 0.1), run_time=0.5)
        self.wait(2.4)
