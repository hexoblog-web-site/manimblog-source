from manim import *

CN = "STLiti"
MONO = "Consolas"

DATA = [["90", "100", "60"], ["66", "78", "83"]]
WIDE = [["12", "100", "60"], ["12000", "78", "83"]]


class CellAlign(Scene):
    """cell_alignment 到底改了啥？先看一组「看不出区别」的数据。"""

    def construct(self):
        title = VGroup(
            Text("cell_alignment", font=MONO, font_size=30, color=BLUE_B),
            Text("：格子里的内容往哪边靠", font=CN, font_size=28, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14)
        title.to_edge(UP, buff=0.34)
        self.play(FadeIn(title), run_time=0.6)

        # ---- 1. 同列内容一样宽：怎么靠都看不出来 ----
        t1 = Table(DATA, arrange_in_grid_config={"cell_alignment": LEFT})
        t1.scale(1.0).move_to(UP * 0.8)
        n1 = VGroup(
            Text("这组数据每列一样宽，", font=CN, font_size=20, color=GREY_A),
            Text("LEFT", font=MONO, font_size=20, color=YELLOW),
            Text(" 和居中看着没差别", font=CN, font_size=20, color=GREY_A),
        ).arrange(RIGHT, buff=0.06)
        n1.next_to(t1, DOWN, buff=0.5)
        self.play(Create(t1), FadeIn(n1), run_time=1.1)
        self.wait(1.6)
        self.play(FadeOut(t1), FadeOut(n1), run_time=0.5)

        # ---- 2. 同列宽度差很多：一眼就看出来 ----
        n2 = Text("LEFT：短的靠左，和 12000 齐边", font=CN, font_size=20, color=TEAL)
        t2 = Table(WIDE, arrange_in_grid_config={"cell_alignment": LEFT})
        t2.scale(1.0).move_to(UP * 0.8)
        n2.next_to(t2, DOWN, buff=0.5)
        self.play(Create(t2), FadeIn(n2), run_time=1.1)
        self.wait(1.6)

        # ---- 3. CENTER / RIGHT ----
        n3 = Text("CENTER：短的居中，两边留白", font=CN, font_size=20, color=GREY_A)
        t3 = Table(WIDE, arrange_in_grid_config={"cell_alignment": ORIGIN})
        t3.scale(1.0).move_to(UP * 0.8)
        n3.next_to(t2, DOWN, buff=0.5)
        self.play(ReplacementTransform(t2, t3), run_time=0.9)
        self.play(FadeTransform(n2, n3), run_time=0.4)
        self.wait(1.3)

        n4 = Text("RIGHT：短的靠右，和 12000 齐边", font=CN, font_size=20, color=ORANGE)
        t4 = Table(WIDE, arrange_in_grid_config={"cell_alignment": RIGHT})
        t4.scale(1.0).move_to(UP * 0.8)
        n4.next_to(t3, DOWN, buff=0.5)
        self.play(ReplacementTransform(t3, t4), run_time=0.9)
        self.play(FadeTransform(n3, n4), run_time=0.4)
        self.wait(1.4)

        tip = VGroup(
            Text("格子宽度 = 这一列最宽的内容 + ", font=CN, font_size=19, color=GREY_A),
            Text("h_buff", font=MONO, font_size=19, color=YELLOW),
            Text("；只有更窄的格子才会动", font=CN, font_size=19, color=GREY_A),
        ).arrange(RIGHT, buff=0.05)
        tip.move_to(DOWN * 2.95)
        self.play(FadeOut(n4), run_time=0.4)
        self.play(FadeIn(tip), run_time=0.5)
        self.wait(2.0)
