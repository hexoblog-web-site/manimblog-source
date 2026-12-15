from manim import *

CN = "STLiti"
MONO = "Consolas"

DATA = [["90", "100", "60"], ["66", "78", "83"]]


class TableBasics(Scene):
    """光给数据是一张裸表；加行列标签才是「看得懂」的表。"""

    def construct(self):
        title = VGroup(
            Text("Table", font=MONO, font_size=32, color=BLUE_B),
            Text(" 先给数据，再挂牌子", font=CN, font_size=30, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16)
        title.to_edge(UP, buff=0.34)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        # ---- 1. 裸表：只有数据 ----
        t1 = Table(DATA).scale(0.95).move_to(UP * 0.5)
        self.play(Create(t1), run_time=1.1)

        note1 = Text("默认只有数据，谁是谁全靠猜", font=CN, font_size=20, color=GREY_A)
        note1.next_to(t1, DOWN, buff=0.45)
        self.play(FadeIn(note1), run_time=0.5)
        self.wait(1.2)

        self.play(FadeOut(t1), FadeOut(note1), run_time=0.5)

        # ---- 2. 挂牌子 ----
        cols = [Text("小红", font=CN), Text("小华", font=CN), Text("小明", font=CN)]
        rows = [Text("语文", font=CN), Text("数学", font=CN)]
        t2 = Table(DATA, row_labels=rows, col_labels=cols)
        t2.scale(0.78).move_to(UP * 0.55)
        self.play(Create(t2), run_time=1.3)

        note2 = VGroup(
            Text("col_labels", font=MONO, font_size=22, color=TEAL),
            Text(" 放上面，", font=CN, font_size=22, color=TEAL),
            Text("row_labels", font=MONO, font_size=22, color=TEAL),
            Text(" 放左边", font=CN, font_size=22, color=TEAL),
        ).arrange(RIGHT, buff=0.1)
        note2.next_to(t2, DOWN, buff=0.5)
        self.play(FadeIn(note2), run_time=0.6)
        self.wait(0.9)

        # ---- 3. 指一格：这才是「看得懂」 ----
        cell = t2.get_entries_without_labels()[0]      # 数据区左上角那格：90
        box = SurroundingRectangle(cell, color=YELLOW, buff=0.12, stroke_width=2.4)
        tip = VGroup(
            Text("这一格 = 小红 · 语文 = ", font=CN, font_size=22, color=YELLOW),
            Text("90", font=MONO, font_size=22, color=YELLOW),
        ).arrange(RIGHT, buff=0.08)
        tip.next_to(t2, DOWN, buff=0.5)
        self.play(FadeOut(note2), run_time=0.35)
        self.play(Create(box), FadeIn(tip), run_time=0.7)
        self.wait(1.8)

        # ---- 4. 左上角那块空格，可以填东西 ----
        tl = MathTex(r"y=\sum x_i", color=RED).scale(0.9)
        tl.move_to(t2.get_cell((1, 1)).get_center())
        tag = VGroup(
            Text("左上角空着？用 ", font=CN, font_size=22, color=RED),
            Text("top_left_entry", font=MONO, font_size=22, color=RED),
            Text(" 填", font=CN, font_size=22, color=RED),
        ).arrange(RIGHT, buff=0.08)
        tag.next_to(t2, DOWN, buff=0.5)
        self.play(FadeOut(box), FadeOut(tip), run_time=0.35)
        self.play(FadeIn(tl, scale=1.4), FadeIn(tag), run_time=0.8)
        self.wait(2.4)
