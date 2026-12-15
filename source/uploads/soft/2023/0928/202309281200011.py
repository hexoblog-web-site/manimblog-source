from manim import *

CN = "STLiti"
MONO = "Consolas"


class NumberWithLabels(Scene):
    """数字与文字标签：group_with_commas / include_sign / unit 三种格式化，中英混排拆 VGroup。"""

    def construct(self):
        title = VGroup(
            Text("数字与文字标签", font=CN, font_size=30, color=BLUE_B),
            Text("  千分位 · 正负号 · 单位", font=CN, font_size=17, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.6)

        rows = [
            (Integer(1234567).scale(1.7).set_color(YELLOW),
             "group_with_commas=True", "千分位"),
            (Integer(5, include_sign=True).scale(1.7).set_color(TEAL),
             "include_sign=True", "保留正负号"),
            (Integer(42, unit="km").scale(1.7).set_color(RED_C),
             "unit='km'", "附带单位"),
        ]
        for idx, (num, code, cn) in enumerate(rows):
            y = 1.4 - idx * 1.5
            num.move_to(LEFT * 3.6 + UP * y)
            lab = VGroup(
                Text(cn, font=CN, font_size=18, color=GRAY_B),
                Text("  " + code, font=MONO, font_size=15, color=GRAY_B),
            ).arrange(RIGHT, buff=0.06).next_to(num, RIGHT, buff=0.5)
            self.play(FadeIn(num), FadeIn(lab), run_time=0.7)

        note = VGroup(
            Text("中文用 ", font=CN, font_size=15, color=GRAY_B),
            Text("STLiti", font=MONO, font_size=15, color=GRAY_B),
            Text("，代码用 ", font=CN, font_size=15, color=GRAY_B),
            Text("Consolas", font=MONO, font_size=15, color=GRAY_B),
            Text("，同句拆 ", font=CN, font_size=15, color=GRAY_B),
            Text("VGroup.arrange(RIGHT)", font=MONO, font_size=14, color=GRAY_B),
        ).arrange(RIGHT, buff=0.04).to_edge(DOWN, buff=0.45)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(1.2)
