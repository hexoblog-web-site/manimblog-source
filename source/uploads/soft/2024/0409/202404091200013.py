from manim import *

CN = "STLiti"
MONO = "Consolas"

DATA = [["90", "100", "60"], ["66", "78", "83"]]


class BackgroundConfig(Scene):
    """两种背景：一格一块，还是整张一块。默认色是黑的，黑底上等于没有。"""

    def construct(self):
        title = VGroup(
            Text("entries_background_color", font=MONO, font_size=26, color=BLUE_B),
            Text(" 与整表背景", font=CN, font_size=26, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12)
        title.to_edge(UP, buff=0.34)
        self.play(FadeIn(title), run_time=0.6)

        cap = Text("默认背景是 BLACK，黑底上根本看不见", font=CN, font_size=21, color=GREY_A)
        t = Table(
            DATA,
            add_background_rectangles_to_entries=True,
        ).scale(1.06).move_to(UP * 0.72)
        cap.next_to(t, DOWN, buff=0.5)
        self.play(Create(t), run_time=1.0)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(1.2)

        # ---- 换个颜色就出来了 ----
        t1 = Table(
            DATA,
            add_background_rectangles_to_entries=True,
            entries_background_color=BLUE_D,
        ).scale(1.06).move_to(UP * 0.72)
        c1 = Text("entries_background_color=BLUE_D：一格一块", font=CN, font_size=21, color=BLUE_C)
        c1.next_to(t1, DOWN, buff=0.5)
        self.play(ReplacementTransform(t, t1), run_time=0.9)
        self.play(FadeTransform(cap, c1), run_time=0.4)
        self.wait(1.4)

        # ---- 整张表 ----
        t2 = Table(
            DATA,
            include_background_rectangle=True,
            background_rectangle_color=GREY_C,
            include_outer_lines=True,
        ).scale(1.06).move_to(UP * 0.72)
        c2 = Text("include_background_rectangle=True：整张一块", font=CN, font_size=21, color=GREY_A)
        c2.next_to(t2, DOWN, buff=0.5)
        self.play(ReplacementTransform(t1, t2), run_time=0.9)
        self.play(FadeTransform(c1, c2), run_time=0.4)
        self.wait(1.4)

        # ---- 事后加：add_background_to_entries ----
        t3 = Table(DATA, include_outer_lines=True).scale(1.06).move_to(UP * 0.72)
        c3 = VGroup(
            Text("t.add_background_to_entries(", font=MONO, font_size=20, color=YELLOW),
            Text("color=BLUE_D", font=MONO, font_size=20, color=YELLOW),
            Text(")：建完也能补", font=CN, font_size=20, color=YELLOW),
        ).arrange(RIGHT, buff=0.05)
        c3.next_to(t3, DOWN, buff=0.5)
        self.play(ReplacementTransform(t2, t3), run_time=0.9)
        self.play(FadeTransform(c2, c3), run_time=0.4)
        t3.add_background_to_entries(color=BLUE_D)
        rects = [e.background_rectangle for e in t3.get_entries()]
        self.play(*[FadeIn(r) for r in rects], run_time=0.9)
        self.wait(2.0)
