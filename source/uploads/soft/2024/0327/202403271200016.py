from manim import *

CN = "STLiti"
MONO = "Consolas"


class LabeledLineDemo(Scene):
    """原稿 5 个参数只有 label/label_position 存在；样式走三个 *_config 字典。"""

    def construct(self):
        title = VGroup(
            Text("直线上的标签", font=CN, font_size=32, color=BLUE_B),
            Text("  LabeledLine", font=MONO, font_size=26, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.35)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        rule = Line(LEFT * 6.5, RIGHT * 6.5, color=BLUE)
        rule.next_to(title, DOWN, buff=0.25)
        self.play(Create(rule), run_time=0.6)

        start, end = LEFT * 3, RIGHT * 3
        l_formula = LabeledLine(label=r"y=kx+b", start=start, end=end,
                                label_config={"font_size": 28})
        l_chinese = LabeledLine(label=Text("中文说明", font=CN, font_size=28),
                                start=start, end=end)
        l_root = LabeledLine(label=r"z=\sqrt{x^2+y^2}", start=start, end=end,
                             label_config={"font_size": 28})
        l_box = LabeledLine(label=Text("标签背景", font=CN, font_size=28),
                            start=start, end=end,
                            box_config={"fill_color": GREEN, "fill_opacity": 1})
        lines = VGroup(l_formula, l_chinese, l_root, l_box)
        lines.arrange(DOWN, buff=0.72).shift(DOWN * 0.55)
        for line in lines:
            self.play(FadeIn(line, shift=UP * 0.15), run_time=0.9)

        tip1 = VGroup(
            Text("原稿的 ", font=CN, font_size=15, color=RED),
            Text("font_size / label_color / label_frame", font=MONO, font_size=15, color=RED),
            Text(" 等参数不存在，会 ", font=CN, font_size=15, color=RED),
            Text("TypeError", font=MONO, font_size=15, color=RED),
        ).arrange(RIGHT, buff=0.03).move_to(DOWN * 2.85)
        tip2 = VGroup(
            Text("样式入口是 ", font=CN, font_size=15, color=YELLOW),
            Text("label_config / box_config / frame_config", font=MONO, font_size=15, color=YELLOW),
            Text("（dict）；", font=CN, font_size=15, color=YELLOW),
            Text("label_position", font=MONO, font_size=15, color=YELLOW),
            Text(" 默认 ", font=CN, font_size=15, color=YELLOW),
            Text("0.5", font=MONO, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.03).move_to(DOWN * 3.35)
        self.play(FadeIn(tip1, shift=UP * 0.08), FadeIn(tip2, shift=UP * 0.08),
                  run_time=0.5)
        self.wait(2.2)
