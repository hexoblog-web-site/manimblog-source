from manim import *

CN = "STLiti"
MONO = "Consolas"


class MarkupMix(Scene):
    """MarkupText：富文本标记 + 中文 Text 混排。049 篇深挖标记语法，本篇聚焦混排。"""

    def construct(self):
        title = VGroup(
            Text("富文本：", font=CN, font_size=28, color=BLUE_B),
            Text("MarkupText", font=MONO, font_size=22, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        # 富文本标记（英文标记，字体用 Consolas）
        m1 = MarkupText(
            '<b>bold</b>  <i>italic</i>  <u>underline</u>',
            font=MONO, font_size=26, color=WHITE,
        ).move_to(UP * 2.0)
        self.play(FadeIn(m1), run_time=0.9)

        m2 = MarkupText(
            'H<sub>2</sub>O   x<sup>2</sup> + y<sup>2</sup>',
            font=MONO, font_size=28, color=TEAL,
        ).move_to(UP * 1.15)
        self.play(FadeIn(m2), run_time=0.9)

        # 中英混排：中文说明 + 富文本结果
        cap = VGroup(
            Text("下标标记：", font=CN, font_size=22, color=GOLD),
            MarkupText('<b>H<sub>2</sub>O</b>', font=MONO, font_size=24, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).move_to(DOWN * 0.1)
        self.play(FadeIn(cap), run_time=0.7)

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=YELLOW),
            Text("MarkupText", font=MONO, font_size=15, color=YELLOW),
            Text(" 继承 ", font=CN, font_size=15, color=YELLOW),
            Text("SVGMobject", font=MONO, font_size=15, color=YELLOW),
            Text("，支持 b/i/u/sub/sup，可与 Text 混排", font=CN, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 1.4)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.0)
