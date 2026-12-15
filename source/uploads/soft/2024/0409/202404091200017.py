from manim import *

CN = "STLiti"
MONO = "Consolas"

DATA = [["90", "100", "60"], ["66", "78", "83"]]


class CellAndRow(Scene):
    """get_cell 的坐标从 (1,1) 起算，还把行列标签也算进去了。"""

    def construct(self):
        title = VGroup(
            Text("get_cell", font=MONO, font_size=30, color=BLUE_B),
            Text("：坐标从哪算起", font=CN, font_size=28, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14)
        title.to_edge(UP, buff=0.34)
        self.play(FadeIn(title), run_time=0.6)

        cols = [Text("小红", font=CN), Text("小华", font=CN), Text("小明", font=CN)]
        rows = [Text("语文", font=CN), Text("数学", font=CN)]
        t = Table(DATA, row_labels=rows, col_labels=cols)
        t.scale(0.74).move_to(UP * 0.55)
        self.play(Create(t), run_time=1.2)

        # ---- 坐标网格：3 行 x 4 列，从左上角 (1,1) 开始 ----
        idx = VGroup()
        for r in range(1, 4):
            for c in range(1, 5):
                lab = Text("(%d,%d)" % (r, c), font=MONO, font_size=13, color=GREY_B)
                lab.move_to(t.get_cell((r, c)).get_corner(UL) + RIGHT * 0.16 + DOWN * 0.14,
                            aligned_edge=UL)
                idx.add(lab)
        n1 = Text("3 行 4 列 —— 标签也各占一行一列", font=CN, font_size=21, color=GREY_A)
        n1.next_to(t, DOWN, buff=0.45)
        self.play(FadeIn(idx, lag_ratio=0.02), FadeIn(n1), run_time=1.2)
        self.wait(1.6)

        # ---- (2,2) 就是 90 ----
        cell = t.get_cell((2, 2), color=RED).set_fill(opacity=0).set_stroke(width=3)
        n2 = VGroup(
            Text("(2,2)", font=MONO, font_size=21, color=RED),
            Text(" 才是第一格数据：90", font=CN, font_size=21, color=RED),
        ).arrange(RIGHT, buff=0.06)
        n2.next_to(t, DOWN, buff=0.45)
        self.play(FadeOut(n1), run_time=0.3)
        self.play(Create(cell), FadeIn(n2), run_time=0.8)
        self.play(Indicate(t.get_entries((2, 2)), color=YELLOW), run_time=0.9)
        self.wait(0.8)

        # ---- 高亮 ----
        n3 = Text("add_highlighted_cell：铺一块底色", font=CN, font_size=21, color=YELLOW)
        n3.next_to(t, DOWN, buff=0.45)
        t.add_highlighted_cell((2, 2), color=YELLOW, fill_opacity=0.55)
        self.play(FadeOut(cell), FadeOut(idx), FadeOut(n2), FadeIn(n3), run_time=0.6)
        self.wait(1.8)

        # ---- 整行上色：3 个颜色 = 3 行，含表头 ----
        n4 = VGroup(
            Text("set_row_colors", font=MONO, font_size=21, color=BLUE_C),
            Text("：3 个颜色对应 3 行，含表头", font=CN, font_size=21, color=BLUE_C),
        ).arrange(RIGHT, buff=0.06)
        self.play(FadeOut(t), FadeOut(n3), run_time=0.5)

        cols2 = [Text("小红", font=CN), Text("小华", font=CN), Text("小明", font=CN)]
        rows2 = [Text("语文", font=CN), Text("数学", font=CN)]
        t2 = Table(DATA, row_labels=rows2, col_labels=cols2)
        t2.scale(0.74).move_to(UP * 0.55)
        t2.set_row_colors(BLUE_C, YELLOW, RED)
        n4.next_to(t2, DOWN, buff=0.45)
        self.play(Create(t2), FadeIn(n4), run_time=1.1)
        self.wait(2.4)
