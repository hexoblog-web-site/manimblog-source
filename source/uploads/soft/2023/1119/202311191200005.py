from manim import *

CN = "STLiti"
MONO = "Consolas"


class PointsAndLines(Scene):
    """点与线：Dot 实为 Circle 子类；Line 起点终点可控；Arrow 默认 buff=0.25；DashedLine 可调虚线比例。0.22.1 实跑。"""

    def construct(self):
        title = VGroup(
            Text("点与线", font=CN, font_size=30, color=BLUE_B),
            Text("  Dot / Line / Arrow / DashedLine", font=MONO, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.42)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.6)

        # ① 3×3 点阵
        dots = VGroup(*[
            Dot(np.array([x, y, 0.0]), radius=0.12, color=YELLOW)
            for x in (-1.2, 0, 1.2) for y in (0.8, 0, -0.8)
        ]).shift(LEFT * 3.4 + DOWN * 0.1)
        cap1 = VGroup(
            Text("点阵：", font=CN, font_size=18, color=YELLOW),
            Text("Dot(point, radius=0.08)", font=MONO, font_size=15, color=GRAY_B),
        ).arrange(RIGHT, buff=0.05).next_to(dots, DOWN, buff=0.4)
        self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in dots], lag_ratio=0.07), run_time=1.3)
        self.play(FadeIn(cap1), run_time=0.4)
        self.wait(0.5)

        # ② 直线：start / end 实读
        line = Line([-1.6, -0.9, 0], [1.6, 0.9, 0], color=BLUE, stroke_width=5)
        s_dot = Dot(line.get_start(), radius=0.09, color=GREEN)
        e_dot = Dot(line.get_end(), radius=0.09, color=RED)
        line_group = VGroup(line, s_dot, e_dot).shift(RIGHT * 0.4)
        lab_s = Text("start", font=MONO, font_size=13, color=GREEN).next_to(s_dot, DR, buff=0.12)
        lab_e = Text("end", font=MONO, font_size=13, color=RED).next_to(e_dot, UL, buff=0.12)
        cap2 = VGroup(
            Text("直线：", font=CN, font_size=18, color=BLUE),
            Text("Line(start, end, buff=0)", font=MONO, font_size=15, color=GRAY_B),
        ).arrange(RIGHT, buff=0.05).next_to(line_group, DOWN, buff=0.5)
        self.play(FadeOut(dots, cap1), run_time=0.4)
        self.play(Create(line), FadeIn(s_dot), FadeIn(e_dot), run_time=0.9)
        self.play(FadeIn(lab_s), FadeIn(lab_e), FadeIn(cap2), run_time=0.4)
        self.wait(0.6)

        # ③ 箭头 + 虚线并列
        arrow = Arrow([-2.2, 1.0, 0], [2.2, 1.0, 0], buff=0.25, color=TEAL, stroke_width=5)
        dashed = DashedLine([-2.2, -0.7, 0], [2.2, -0.7, 0],
                            dash_length=0.18, dashed_ratio=0.6, color=ORANGE, stroke_width=5)
        cap_a = VGroup(
            Text("箭头：", font=CN, font_size=17, color=TEAL),
            Text("Arrow(buff=0.25)", font=MONO, font_size=14, color=GRAY_B),
        ).arrange(RIGHT, buff=0.05).next_to(arrow, UP, buff=0.22)
        cap_d = VGroup(
            Text("虚线：", font=CN, font_size=17, color=ORANGE),
            Text("DashedLine(dash_length, dashed_ratio)", font=MONO, font_size=12.5, color=GRAY_B),
        ).arrange(RIGHT, buff=0.05).next_to(dashed, DOWN, buff=0.22)
        self.play(FadeOut(line_group, lab_s, lab_e, cap2), run_time=0.4)
        self.play(GrowArrow(arrow), Create(dashed), run_time=1.0)
        self.play(FadeIn(cap_a), FadeIn(cap_d), run_time=0.4)
        self.wait(0.6)

        # ④ 小结
        note = VGroup(
            Text("点继承圆，默认半径 0.08；", font=CN, font_size=15, color=GRAY_B),
            Text("Dot", font=MONO, font_size=15, color=YELLOW),
            Text(" → ", font=MONO, font_size=15, color=GRAY_B),
            Text("Circle", font=MONO, font_size=15, color=YELLOW),
            Text("；线的两端留白为零，箭头却留四分之一。", font=CN, font_size=15, color=GRAY_B),
        ).arrange(RIGHT, buff=0.03).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.5)
