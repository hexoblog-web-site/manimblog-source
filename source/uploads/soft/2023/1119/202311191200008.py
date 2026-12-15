from manim import *

CN = "STLiti"
MONO = "Consolas"


class CirclesAndArcs(Scene):
    """圆与弧：Circle(radius) 的宽高都是 2r；Ellipse(width,height)；Arc 用弧度且默认 9 段。0.22.1 实跑。"""

    def construct(self):
        title = VGroup(
            Text("圆与弧", font=CN, font_size=30, color=BLUE_B),
            Text("  Circle / Ellipse / Arc", font=MONO, font_size=19, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.42)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.6)

        # ① 三个不同半径的圆，横向排开
        circles = VGroup(*[
            Circle(radius=r, color=col, stroke_width=5).shift(RIGHT * x)
            for r, col, x in ((0.7, BLUE, -3.4), (1.1, TEAL, 0), (1.5, ORANGE, 3.8))
        ])
        caps = VGroup(*[
            VGroup(
                Text("半径", font=CN, font_size=14, color=col),
                Text(str(r), font=MONO, font_size=14, color=col),
            ).arrange(RIGHT, buff=0.03).next_to(c, DOWN, buff=0.2)
            for c, r, col in zip(circles, (0.7, 1.1, 1.5), (BLUE, TEAL, ORANGE))
        ])
        cap1 = VGroup(
            Text("圆：", font=CN, font_size=17, color=BLUE),
            Text("Circle(radius)  宽=高=2r", font=MONO, font_size=14, color=GRAY_B),
        ).arrange(RIGHT, buff=0.05).to_edge(DOWN, buff=0.95)
        self.play(LaggedStart(*[Create(c) for c in circles], lag_ratio=0.15), run_time=1.4)
        self.play(FadeIn(caps), FadeIn(cap1), run_time=0.5)
        self.wait(0.6)

        # ② 椭圆：width / height 独立控制
        ell1 = Ellipse(width=2.4, height=1.0, color=GREEN, stroke_width=5).shift(LEFT * 2.6 + DOWN * 0.1)
        ell2 = Ellipse(width=3.6, height=1.8, color=PURPLE, stroke_width=5).shift(RIGHT * 2.6 + DOWN * 0.1)
        lab1 = VGroup(
            Text("宽", font=CN, font_size=14, color=GREEN),
            Text("2.4", font=MONO, font_size=14, color=GREEN),
            Text(" 高", font=CN, font_size=14, color=GREEN),
            Text("1.0", font=MONO, font_size=14, color=GREEN),
        ).arrange(RIGHT, buff=0.03).next_to(ell1, DOWN, buff=0.18)
        lab2 = VGroup(
            Text("宽", font=CN, font_size=14, color=PURPLE),
            Text("3.6", font=MONO, font_size=14, color=PURPLE),
            Text(" 高", font=CN, font_size=14, color=PURPLE),
            Text("1.8", font=MONO, font_size=14, color=PURPLE),
        ).arrange(RIGHT, buff=0.03).next_to(ell2, DOWN, buff=0.18)
        cap2 = VGroup(
            Text("椭圆：", font=CN, font_size=17, color=GREEN),
            Text("Ellipse(width, height)", font=MONO, font_size=14, color=GRAY_B),
        ).arrange(RIGHT, buff=0.05).to_edge(DOWN, buff=0.95)
        self.play(FadeOut(circles, caps, cap1), run_time=0.4)
        self.play(Create(ell1), Create(ell2), run_time=1.0)
        self.play(FadeIn(lab1), FadeIn(lab2), FadeIn(cap2), run_time=0.4)
        self.wait(0.6)

        # ③ 圆弧：angle 是弧度，start_angle 决定起点
        arcs = VGroup(
            Arc(radius=1.2, angle=PI / 2, color=BLUE, stroke_width=6).shift(LEFT * 3.6 + UP * 0.2),
            Arc(radius=1.2, angle=PI, color=TEAL, stroke_width=6).shift(UP * 0.2),
            Arc(radius=1.2, angle=PI / 3, start_angle=PI * 1.5, color=ORANGE, stroke_width=6).shift(RIGHT * 3.6 + UP * 0.2),
        )
        arc_labs = VGroup(*[
            VGroup(
                Text("angle=", font=MONO, font_size=12, color=c),
                Text(t, font=MONO, font_size=12, color=c),
            ).arrange(RIGHT, buff=0.02).next_to(a, DOWN, buff=0.18)
            for a, c, t in zip(arcs, (BLUE, TEAL, ORANGE), ("PI/2", "PI", "PI/3"))
        ])
        cap3 = VGroup(
            Text("圆弧：", font=CN, font_size=17, color=ORANGE),
            Text("Arc(radius, start_angle, angle, num_components=9)", font=MONO, font_size=12.5, color=GRAY_B),
        ).arrange(RIGHT, buff=0.05).to_edge(DOWN, buff=0.95)
        self.play(FadeOut(ell1, ell2, lab1, lab2, cap2), run_time=0.4)
        self.play(LaggedStart(*[Create(a) for a in arcs], lag_ratio=0.15), run_time=1.2)
        self.play(FadeIn(arc_labs), FadeIn(cap3), run_time=0.4)
        self.wait(0.6)

        # ④ 小结
        note = VGroup(
            Text("角度一律用弧度；", font=CN, font_size=15, color=GRAY_B),
            Text("Circle", font=MONO, font_size=15, color=BLUE),
            Text(" 与 ", font=CN, font_size=15, color=GRAY_B),
            Text("Ellipse", font=MONO, font_size=15, color=GREEN),
            Text(" 都走 ", font=CN, font_size=15, color=GRAY_B),
            Text("Arc", font=MONO, font_size=15, color=ORANGE),
            Text(" 的曲线机制，", font=CN, font_size=15, color=GRAY_B),
            Text("num_components", font=MONO, font_size=15, color=GRAY_B),
            Text(" 默认为九段。", font=CN, font_size=15, color=GRAY_B),
        ).arrange(RIGHT, buff=0.02).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.5)
