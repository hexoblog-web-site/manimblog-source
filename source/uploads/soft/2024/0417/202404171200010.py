from manim import *

CN = "STLiti"
MONO = "Consolas"


class EntryColors(Scene):
    """逐个元素上色按行优先；一个元素内部切不开。"""

    def construct(self):
        title = VGroup(
            Text("get_entries()", font=MONO, font_size=32, color=BLUE_B),
            Text(" 按行优先", font=CN, font_size=30, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16)
        title.to_edge(UP, buff=0.3)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        m = Matrix([[1, 2], [3, 4]], h_buff=1.8, v_buff=1.0)
        m.scale(1.45).move_to(UP * 1.15)
        ent = m.get_entries()
        self.play(Create(m), run_time=1.1)

        # 索引标签 0-3
        idx = VGroup()
        for i, e in enumerate(ent):
            t = Text(str(i), font=MONO, font_size=18, color=GREY_B)
            t.next_to(e, UL, buff=0.12)
            idx.add(t)
        self.play(FadeIn(idx, lag_ratio=0.1), run_time=0.6)
        self.wait(0.4)

        n1 = VGroup(
            Text("get_entries()", font=MONO, font_size=21, color=YELLOW),
            Text(" 从左到右、从上到下", font=CN, font_size=21, color=YELLOW),
        ).arrange(RIGHT, buff=0.1)
        n1.next_to(m, DOWN, buff=0.5)
        self.play(FadeIn(n1, shift=UP * 0.12), run_time=0.5)

        for i, c in enumerate((RED, GREEN, BLUE, YELLOW)):
            self.play(ent[i].animate.set_color(c), run_time=0.45)
        self.wait(1.0)

        # 元素内部能不能只改一部分
        self.play(FadeOut(idx), FadeOut(n1), run_time=0.4)
        m2 = Matrix([[r"y=x^2", 2], [3, r"\pi r^2"]], h_buff=2.6, v_buff=1.0,
                    element_alignment_corner=ORIGIN)
        m2.scale(1.15).move_to(UP * 1.55)
        self.play(ReplacementTransform(m, m2), run_time=0.9)

        q = Text("想把 x 单独染红？先看这个元素里有几块", font=CN, font_size=21,
                 color=GREY_A)
        q.move_to(DOWN * 0.45)
        self.play(FadeIn(q, shift=UP * 0.1), run_time=0.5)

        bad = VGroup(
            Text("len(m.get_entries()[0])", font=MONO, font_size=21, color=GREY_A),
            Text("  ->  1", font=MONO, font_size=21, color=RED),
        ).arrange(RIGHT, buff=0.06)
        bad.next_to(q, DOWN, buff=0.45)
        self.play(FadeIn(bad, shift=UP * 0.1), run_time=0.5)

        bad2 = Text("整条 y=x^2 是一块，取 entry[1] 直接 IndexError",
                    font=CN, font_size=19, color=RED)
        bad2.next_to(bad, DOWN, buff=0.32)
        self.play(FadeIn(bad2, shift=UP * 0.1), run_time=0.5)
        self.wait(1.2)

        # 正确做法：MobjectMatrix + 自己拼的 MathTex
        good = VGroup(
            Text('MathTex("y", "=", "x^2")   ->   3', font=MONO, font_size=19,
                 color=GREEN),
            Text("块", font=CN, font_size=19, color=GREEN),
        ).arrange(RIGHT, buff=0.08)
        good.next_to(bad, DOWN, buff=0.38)
        self.play(ReplacementTransform(bad2, good), run_time=0.5)

        m3 = MobjectMatrix(
            [[MathTex("y", "=", "x^2"), MathTex("2")],
             [MathTex("3"), MathTex(r"\pi r^2")]],
            h_buff=2.6, v_buff=1.0, element_alignment_corner=ORIGIN,
        )
        m3.scale(1.15).move_to(UP * 1.55)
        self.play(ReplacementTransform(m2, m3), run_time=0.9)
        g0 = m3.get_entries()[0]
        self.play(g0[0].animate.set_color(RED), run_time=0.45)
        self.play(g0[2].animate.set_color(TEAL), run_time=0.45)

        note = Text("现在 y 和 x^2 是两块，可以分开染", font=CN, font_size=20,
                    color=TEAL)
        note.next_to(good, DOWN, buff=0.32)
        self.play(FadeIn(note, shift=UP * 0.1), run_time=0.5)
        self.wait(2.4)
