from manim import *

CN = "STLiti"
MONO = "Consolas"


class VariableLabel(Scene):
    """Variable 标签+值：label（内含等号）+ tracker + value，一路 updater 同步。0.22.1 实测。"""

    def construct(self):
        header = VGroup(
            Text("Variable：", font=CN, font_size=28, color=BLUE_B),
            Text("label = value", font=MONO, font_size=20, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.35)
        self.play(FadeIn(header), run_time=0.5)

        # 中文标签 + 英文符号：VGroup.arrange(RIGHT) 各用各的字体
        rlabel = VGroup(
            Text("半径", font=CN, font_size=24, color=TEAL),
            Text("r", font=MONO, font_size=20, color=TEAL),
        ).arrange(RIGHT, buff=0.1)
        v1 = Variable(3.14, rlabel, num_decimal_places=2)
        v1.move_to(UP * 2.3)
        self.play(FadeIn(v1), run_time=0.6)

        v2 = Variable(100.123, Text("n", font=MONO, font_size=28, color=GOLD),
                      var_type=Integer)
        v2.move_to(UP * 0.95)
        self.play(FadeIn(v2), run_time=0.6)

        v3 = Variable(5, MathTex(r"\sqrt{x^2+y^2}", font_size=28),
                      var_type=Integer)
        v3.move_to(DOWN * 0.4)
        self.play(FadeIn(v3), run_time=0.6)

        cap = VGroup(
            Text("实测：", font=CN, font_size=15, color=YELLOW),
            Text("submobject = [label, value]", font=MONO, font_size=15, color=YELLOW),
            Text("，label 内含 ", font=CN, font_size=15, color=YELLOW),
            Text('MathTex("=")', font=MONO, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 1.6)
        self.play(FadeIn(cap), run_time=0.5)

        # 三个 tracker 同时驱动：value 上的 updater 把 tracker 值同步进来
        self.play(
            v1.tracker.animate.set_value(6.28),
            v2.tracker.animate.set_value(256),
            v3.tracker.animate.set_value(13),
            run_time=2.0,
        )
        self.wait(0.5)

        note = VGroup(
            Text("关键：", font=CN, font_size=15, color=GOLD),
            Text("tracker.set_value", font=MONO, font_size=15, color=GOLD),
            Text(" 后下一帧才刷新，", font=CN, font_size=15, color=GOLD),
            Text("v.value.update(0)", font=MONO, font_size=15, color=GOLD),
            Text(" 可手动触发", font=CN, font_size=15, color=GOLD),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 2.8)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(1.0)
