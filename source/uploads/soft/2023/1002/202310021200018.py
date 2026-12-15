from manim import *

CN = "STLiti"
MONO = "Consolas"


class DynamicDashboard(Scene):
    """综合动态变量：Variable + ValueTracker + 几何体 + always_redraw 一起联动。0.22.1 实测。"""

    def construct(self):
        header = VGroup(
            Text("综合实战：", font=CN, font_size=28, color=BLUE_B),
            Text("动态变量仪表盘", font=CN, font_size=22, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.35)
        self.play(FadeIn(header), run_time=0.5)

        t = ValueTracker(1.0)

        # 左侧：半径与面积两个数值，都挂 updater 从同一个 tracker 读值
        rlab = VGroup(
            Text("半径 ", font=CN, font_size=20, color=TEAL),
            Text("r", font=MONO, font_size=20, color=TEAL),
            MathTex("=", font_size=22, color=TEAL),
        ).arrange(RIGHT, buff=0.1).move_to(LEFT * 4.6 + UP * 1.8)
        rnum = DecimalNumber(1.0, num_decimal_places=2, font_size=34, color=TEAL)
        rnum.next_to(rlab, RIGHT, buff=0.2)
        rnum.add_updater(lambda m: m.set_value(t.get_value()))
        self.play(FadeIn(rlab), FadeIn(rnum), run_time=0.6)

        slabel = VGroup(
            Text("面积 ", font=CN, font_size=20, color=GOLD),
            MathTex(r"S=\pi r^2", font_size=24, color=GOLD),
            MathTex("=", font_size=22, color=GOLD),
        ).arrange(RIGHT, buff=0.1).move_to(LEFT * 4.6 + UP * 0.6)
        snum = DecimalNumber(3.14, num_decimal_places=2, font_size=34, color=GOLD)
        snum.next_to(slabel, RIGHT, buff=0.2)
        snum.add_updater(lambda m: m.set_value(np.pi * t.get_value() ** 2))
        self.play(FadeIn(slabel), FadeIn(snum), run_time=0.6)

        # 右侧：圆随 tracker 改半径；方块用 always_redraw 每帧重建
        circle = Circle(radius=1.0, color=BLUE_B, stroke_width=4)
        circle.add_updater(lambda m: m.set_width(t.get_value() * 2))
        circle.shift(RIGHT * 3.2 + UP * 1.0)
        self.play(FadeIn(circle), run_time=0.6)

        square = always_redraw(lambda: Square(
            side_length=t.get_value() * 1.6, color=PURPLE, stroke_width=4
        ).shift(RIGHT * 3.2 + DOWN * 1.7))
        self.add(square)

        cap = VGroup(
            Text("同一数据源：", font=CN, font_size=16, color=GOLD),
            Text("ValueTracker", font=MONO, font_size=16, color=GOLD),
        ).arrange(RIGHT, buff=0.1).move_to(LEFT * 4.6 + DOWN * 1.3)
        self.play(FadeIn(cap), run_time=0.5)

        self.play(t.animate.set_value(2.2), run_time=2.0)
        self.play(t.animate.set_value(1.4), run_time=1.2)

        note = VGroup(
            Text("实测：", font=CN, font_size=14, color=YELLOW),
            Text("always_redraw", font=MONO, font_size=14, color=YELLOW),
            Text(" 每帧 ", font=CN, font_size=14, color=YELLOW),
            Text("func()", font=MONO, font_size=14, color=YELLOW),
            Text(" 重建后 ", font=CN, font_size=14, color=YELLOW),
            Text("become", font=MONO, font_size=14, color=YELLOW),
            Text(" 换轮廓", font=CN, font_size=14, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 3.3)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(1.0)
