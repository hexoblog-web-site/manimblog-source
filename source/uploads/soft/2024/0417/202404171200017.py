from manim import *

CN = "STLiti"
MONO = "Consolas"


class SpacingAndBackground(Scene):
    """步长决定位置；背景默认黑，黑底上只剩描边看得见；上色会把背景一起染。"""

    def construct(self):
        title = VGroup(
            Text("v_buff", font=MONO, font_size=30, color=BLUE_B),
            Text(" / ", font=MONO, font_size=30, color=GREY_B),
            Text("h_buff", font=MONO, font_size=30, color=BLUE_B),
            Text(" 是格点距离", font=CN, font_size=28, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12)
        title.to_edge(UP, buff=0.3)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        # ---- 1) 宽元素撞上左邻居 ----
        m = Matrix([["9", "1234567", "9"]], h_buff=1.3, v_buff=0.9)
        m.scale(1.3).move_to(UP * 1.15)
        self.play(Create(m), run_time=1.1)

        e = m.get_entries()
        e[0].set_color(YELLOW)
        e[1].set_color(TEAL)
        x0, x1 = e[1].get_left()[0], e[0].get_right()[0]
        y0 = max(e[0].get_bottom()[1], e[1].get_bottom()[1])
        y1 = min(e[0].get_top()[1], e[1].get_top()[1])
        hit = VGroup(
            Arrow(
                start=[(x0 + x1) / 2, 2.55, 0],
                end=[(x0 + x1) / 2, y1 + 0.04, 0],
                color=RED, buff=0, stroke_width=3,
                max_tip_length_to_length_ratio=0.22,
            ),
            Text("这里叠在一起", font=CN, font_size=17, color=RED),
        )
        hit[1].next_to(hit[0], UP, buff=0.1)

        n1 = VGroup(
            Text("h_buff=1.3", font=MONO, font_size=20, color=YELLOW),
            Text(" 只是相邻元素对齐点的距离", font=CN, font_size=20, color=YELLOW),
        ).arrange(RIGHT, buff=0.1)
        n1.next_to(m, DOWN, buff=0.55)
        self.play(FadeIn(n1, shift=UP * 0.1), run_time=0.5)
        self.play(Create(hit[0]), FadeIn(hit[1]), run_time=0.6)

        n2 = Text("内容比 h_buff 宽，就压到左邻居身上 —— 不会自动让开",
                  font=CN, font_size=19, color=RED)
        n2.next_to(n1, DOWN, buff=0.3)
        self.play(FadeIn(n2, shift=UP * 0.1), run_time=0.5)
        self.wait(1.8)

        # ---- 2) 背景块 ----
        self.play(FadeOut(m), FadeOut(n1), FadeOut(n2), FadeOut(hit), run_time=0.5)
        title2 = VGroup(
            Text("背景块：整表一块", font=CN, font_size=28, color=BLUE_B),
            Text("  /  ", font=MONO, font_size=28, color=GREY_B),
            Text("每格一块", font=CN, font_size=28, color=BLUE_B),
        ).arrange(RIGHT, buff=0.1)
        title2.to_edge(UP, buff=0.32)
        self.play(ReplacementTransform(title, title2), run_time=0.6)

        cases = [
            (dict(), "什么都不加"),
            (dict(include_background_rectangle=True), "整表一块"),
            (dict(add_background_rectangles_to_entries=True), "每格一块"),
        ]
        grp, outlines = VGroup(), VGroup()
        for x, (kw, name) in zip((-4.2, 0.0, 4.2), cases):
            mm = Matrix([[1, 2], [3, 4]], h_buff=1.3, v_buff=0.8, **kw)
            mm.scale(0.85).move_to(RIGHT * x + UP * 1.0)
            lab = Text(name, font=CN, font_size=18, color=GREY_A)
            lab.move_to(RIGHT * x + DOWN * 0.15)
            grp.add(VGroup(mm, lab))

            if name == "整表一块":
                for s in mm.submobjects:
                    if type(s).__name__ == "BackgroundRectangle":
                        outlines.add(SurroundingRectangle(
                            s, color=YELLOW, buff=0.02, stroke_width=2))
            elif name == "每格一块":
                for en in mm.get_entries():
                    outlines.add(SurroundingRectangle(
                        en.background_rectangle, color=YELLOW, buff=0.02,
                        stroke_width=2))

        self.play(*[Create(g[0]) for g in grp], run_time=1.0)
        self.play(*[FadeIn(g[1]) for g in grp], run_time=0.5)
        self.play(LaggedStart(*[Create(o) for o in outlines], lag_ratio=0.25),
                  run_time=1.2)

        n3 = Text("块一直都在，只是默认黑色 —— 黑底上只能靠描边找出来",
                  font=CN, font_size=19, color=YELLOW)
        n3.move_to(DOWN * 1.25)
        self.play(FadeIn(n3, shift=UP * 0.1), run_time=0.6)
        self.wait(1.8)

        # ---- 3) 上色会把背景一起染 ----
        self.play(FadeOut(grp), FadeOut(outlines), FadeOut(n3), run_time=0.5)
        title3 = VGroup(
            Text("先上色", font=CN, font_size=28, color=BLUE_B),
            Text(" 还是先加背景", font=CN, font_size=28, color=BLUE_B),
        ).arrange(RIGHT, buff=0.1)
        title3.to_edge(UP, buff=0.32)
        self.play(ReplacementTransform(title2, title3), run_time=0.5)

        m3 = Matrix([[1, 2], [3, 4]], h_buff=2.0, v_buff=1.0,
                    add_background_rectangles_to_entries=True)
        m3.scale(1.1).move_to(UP * 1.1)
        self.play(Create(m3), run_time=1.0)

        n4 = Text("顺序 A：先加背景，再给第一格上色", font=CN, font_size=20,
                  color=GREY_A)
        n4.move_to(DOWN * 0.35)
        self.play(FadeIn(n4, shift=UP * 0.1), run_time=0.5)
        self.play(m3.get_entries()[0].animate.set_color(RED), run_time=0.9)

        n5 = Text("底色块跟着变红，字和底同色 —— 糊了", font=CN, font_size=20,
                  color=RED)
        n5.next_to(n4, DOWN, buff=0.32)
        self.play(FadeIn(n5, shift=UP * 0.1), run_time=0.5)
        self.wait(2.4)
