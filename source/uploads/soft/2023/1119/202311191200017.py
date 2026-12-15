from manim import *

CN = "STLiti"
MONO = "Consolas"


class RegularPolygonsAndCorners(Scene):
    """正多边形与圆角：RegularPolygon 不继承 Polygon；顶点全在单位圆上；corner_radius 可传列表逐角设置。0.22.1 实跑。"""

    def construct(self):
        title = VGroup(
            Text("正多边形与圆角", font=CN, font_size=29, color=BLUE_B),
            Text("  RegularPolygon / start_angle / corner_radius", font=MONO, font_size=15, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.42)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.6)

        # ① n=3/4/6/8：点数 12/16/24/32
        rps = VGroup(*[
            RegularPolygon(n=n, color=c, stroke_width=5).shift(RIGHT * x + DOWN * 0.15)
            for n, c, x in ((3, BLUE, -4.8), (4, TEAL, -1.6), (6, ORANGE, 1.6), (8, PURPLE, 4.8))
        ])
        rplabs = VGroup(*[
            VGroup(
                Text("n=", font=MONO, font_size=13, color=c),
                Text(str(n), font=MONO, font_size=13, color=c),
                Text(" · ", font=MONO, font_size=12, color=GRAY_B),
                Text(str(n * 4), font=MONO, font_size=12, color=GRAY_B),
                Text(" 点", font=CN, font_size=12, color=GRAY_B),
            ).arrange(RIGHT, buff=0.02).next_to(rp, DOWN, buff=0.18)
            for rp, n, c in zip(rps, (3, 4, 6, 8), (BLUE, TEAL, ORANGE, PURPLE))
        ])
        cap1 = VGroup(
            Text("正多边形：", font=CN, font_size=17, color=BLUE),
            Text("RegularPolygon(n)  顶点全在单位圆上", font=MONO, font_size=13, color=GRAY_B),
        ).arrange(RIGHT, buff=0.05).to_edge(DOWN, buff=0.95)
        self.play(LaggedStart(*[Create(rp) for rp in rps], lag_ratio=0.14), run_time=1.4)
        self.play(FadeIn(rplabs), FadeIn(cap1), run_time=0.5)
        self.wait(0.6)

        # ② start_angle 改变首顶点
        q0 = RegularPolygon(n=4, start_angle=0, color=GREEN, stroke_width=5).shift(LEFT * 3.6 + DOWN * 0.1)
        q45 = RegularPolygon(n=4, start_angle=PI / 4, color=MAROON, stroke_width=5).shift(RIGHT * 3.6 + DOWN * 0.1)
        d0 = Dot(q0.get_vertices()[0], radius=0.1, color=YELLOW)
        d45 = Dot(q45.get_vertices()[0], radius=0.1, color=YELLOW)
        lab0 = VGroup(
            Text("start_angle=", font=MONO, font_size=12, color=GREEN),
            Text("0", font=MONO, font_size=12, color=GREEN),
            Text("  v0=", font=MONO, font_size=12, color=GRAY_B),
            Text("(1, 0)", font=MONO, font_size=12, color=YELLOW),
        ).arrange(RIGHT, buff=0.02).next_to(q0, DOWN, buff=0.18)
        lab45 = VGroup(
            Text("start_angle=", font=MONO, font_size=12, color=MAROON),
            Text("PI/4", font=MONO, font_size=12, color=MAROON),
            Text("  v0=", font=MONO, font_size=12, color=GRAY_B),
            Text("(0.71, 0.71)", font=MONO, font_size=12, color=YELLOW),
        ).arrange(RIGHT, buff=0.02).next_to(q45, DOWN, buff=0.18)
        cap2 = VGroup(
            Text("起始角：", font=CN, font_size=17, color=GREEN),
            Text("RegularPolygon(n, start_angle)", font=MONO, font_size=13, color=GRAY_B),
        ).arrange(RIGHT, buff=0.05).to_edge(DOWN, buff=0.95)
        self.play(FadeOut(rps, rplabs, cap1), run_time=0.4)
        self.play(Create(q0), Create(q45), FadeIn(d0), FadeIn(d45), run_time=1.0)
        self.play(FadeIn(lab0), FadeIn(lab45), FadeIn(cap2), run_time=0.45)
        self.wait(0.6)

        # ③ 边数趋多 → 逼近圆；圆角逐角设置
        many = RegularPolygon(n=24, color=BLUE, stroke_width=4).shift(LEFT * 3.5 + DOWN * 0.1)
        circ = Circle(radius=1, color=ORANGE, stroke_width=3).shift(LEFT * 3.5 + DOWN * 0.1)
        cap3a = VGroup(
            Text("n=24 → 逼近圆", font=CN, font_size=16, color=BLUE),
        ).next_to(many, DOWN, buff=0.2)
        rr = RoundedRectangle(corner_radius=[0.1, 0.3, 0.6, 0.9], width=3.6, height=2.2,
                              color=TEAL, stroke_width=5).shift(RIGHT * 3.6 + DOWN * 0.1)
        cap3b = VGroup(
            Text("逐角圆角：", font=CN, font_size=15, color=TEAL),
            Text("corner_radius=[0.1,0.3,0.6,0.9]", font=MONO, font_size=11.5, color=GRAY_B),
        ).arrange(RIGHT, buff=0.04).next_to(rr, DOWN, buff=0.2)
        self.play(FadeOut(q0, q45, d0, d45, lab0, lab45, cap2), run_time=0.4)
        self.play(Create(many), Create(circ), Create(rr), run_time=1.1)
        self.play(FadeIn(cap3a), FadeIn(cap3b), run_time=0.45)
        self.wait(0.6)

        # ④ 小结
        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=GRAY_B),
            Text("RegularPolygon", font=MONO, font_size=14, color=BLUE),
            Text(" 不继承 ", font=CN, font_size=15, color=GRAY_B),
            Text("Polygon", font=MONO, font_size=14, color=TEAL),
            Text("（走 ", font=CN, font_size=15, color=GRAY_B),
            Text("RegularPolygram", font=MONO, font_size=14, color=BLUE),
            Text("）；", font=CN, font_size=15, color=GRAY_B),
            Text("get_center()", font=MONO, font_size=14, color=ORANGE),
            Text(" 是包围盒中心，奇数边会偏移。", font=CN, font_size=15, color=GRAY_B),
        ).arrange(RIGHT, buff=0.02).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.5)
