from manim import *

CN = "STLiti"
MONO = "Consolas"


class SquaresAndRectangles(Scene):
    """正方形与矩形：Square 只是 Rectangle 的边长别名；Rectangle 顶点顺序 UR,UL,DL,DR；圆角把 16 点变 32 点。0.22.1 实跑。"""

    def construct(self):
        title = VGroup(
            Text("正方形与矩形", font=CN, font_size=30, color=BLUE_B),
            Text("  Square / Rectangle / RoundedRectangle", font=MONO, font_size=16, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.42)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.6)

        # ① 正方形：side_length
        squares = VGroup(*[
            Square(side_length=s, color=c, stroke_width=5).shift(RIGHT * x + DOWN * 0.1)
            for s, c, x in ((1.0, BLUE, -3.8), (1.5, TEAL, 0), (2.0, ORANGE, 4.0))
        ])
        sqlabs = VGroup(*[
            VGroup(
                Text("边长", font=CN, font_size=14, color=c),
                Text(str(s), font=MONO, font_size=14, color=c),
            ).arrange(RIGHT, buff=0.03).next_to(q, DOWN, buff=0.18)
            for q, s, c in zip(squares, (1.0, 1.5, 2.0), (BLUE, TEAL, ORANGE))
        ])
        cap1 = VGroup(
            Text("正方形：", font=CN, font_size=17, color=BLUE),
            Text("Square(side_length) → Rectangle(高=宽)", font=MONO, font_size=13, color=GRAY_B),
        ).arrange(RIGHT, buff=0.05).to_edge(DOWN, buff=0.95)
        self.play(LaggedStart(*[Create(q) for q in squares], lag_ratio=0.15), run_time=1.3)
        self.play(FadeIn(sqlabs), FadeIn(cap1), run_time=0.45)
        self.wait(0.6)

        # ② 矩形：width / height 独立 + 网格参数
        rects = VGroup(
            Rectangle(width=1.6, height=1.0, color=GREEN, stroke_width=5).shift(LEFT * 3.9 + DOWN * 0.1),
            Rectangle(width=2.4, height=1.5, color=PURPLE, stroke_width=5).shift(DOWN * 0.1),
            Rectangle(width=3.4, height=2.1, color=YELLOW, stroke_width=5,
                      grid_xstep=0.85, grid_ystep=0.7).shift(RIGHT * 4.1 + DOWN * 0.1),
        )
        rlabs = VGroup(*[
            VGroup(
                Text("宽", font=CN, font_size=13, color=c),
                Text(w, font=MONO, font_size=13, color=c),
                Text(" 高", font=CN, font_size=13, color=c),
                Text(h, font=MONO, font_size=13, color=c),
            ).arrange(RIGHT, buff=0.02).next_to(r, DOWN, buff=0.16)
            for r, c, w, h in zip(rects, (GREEN, PURPLE, YELLOW), ("1.6", "2.4", "3.4"), ("1.0", "1.5", "2.1"))
        ])
        cap2 = VGroup(
            Text("矩形：", font=CN, font_size=17, color=GREEN),
            Text("Rectangle(width, height, grid_xstep, grid_ystep)", font=MONO, font_size=12, color=GRAY_B),
        ).arrange(RIGHT, buff=0.05).to_edge(DOWN, buff=0.95)
        self.play(FadeOut(squares, sqlabs, cap1), run_time=0.4)
        self.play(LaggedStart(*[Create(r) for r in rects], lag_ratio=0.15), run_time=1.3)
        self.play(FadeIn(rlabs), FadeIn(cap2), run_time=0.45)
        self.wait(0.6)

        # ③ 圆角矩形：corner_radius
        rrs = VGroup(*[
            RoundedRectangle(corner_radius=cr, width=3.0, height=2.0, color=c, stroke_width=5).shift(RIGHT * x + DOWN * 0.1)
            for cr, c, x in ((0.2, BLUE, -3.9), (0.6, TEAL, 0), (1.0, ORANGE, 3.9))
        ])
        rrlabs = VGroup(*[
            VGroup(
                Text("圆角", font=CN, font_size=13, color=c),
                Text(str(cr), font=MONO, font_size=13, color=c),
            ).arrange(RIGHT, buff=0.03).next_to(rr, DOWN, buff=0.16)
            for rr, cr, c in zip(rrs, (0.2, 0.6, 1.0), (BLUE, TEAL, ORANGE))
        ])
        cap3 = VGroup(
            Text("圆角矩形：", font=CN, font_size=17, color=ORANGE),
            Text("RoundedRectangle(corner_radius)", font=MONO, font_size=13, color=GRAY_B),
        ).arrange(RIGHT, buff=0.05).to_edge(DOWN, buff=0.95)
        self.play(FadeOut(rects, rlabs, cap2), run_time=0.4)
        self.play(LaggedStart(*[Create(rr) for rr in rrs], lag_ratio=0.15), run_time=1.3)
        self.play(FadeIn(rrlabs), FadeIn(cap3), run_time=0.45)
        self.wait(0.6)

        # ④ 小结
        note = VGroup(
            Text("继承链 ", font=CN, font_size=15, color=GRAY_B),
            Text("Square → Rectangle → Polygon → Polygram → VMobject", font=MONO, font_size=13, color=BLUE),
            Text("；圆角半径为零时仅 ", font=CN, font_size=15, color=GRAY_B),
            Text("16", font=MONO, font_size=15, color=TEAL),
            Text(" 点，大于零变 ", font=CN, font_size=15, color=GRAY_B),
            Text("32", font=MONO, font_size=15, color=TEAL),
            Text(" 点。", font=CN, font_size=15, color=GRAY_B),
        ).arrange(RIGHT, buff=0.02).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.5)
