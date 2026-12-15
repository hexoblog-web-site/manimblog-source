from manim import *

CN = "STLiti"
MONO = "Consolas"


class TitlePosition(Scene):
    """标题定位：Title 构造即自动 to_edge(UP)，buff 可调，move_to 可精确放置。0.22.1 实测。"""

    def construct(self):
        # 默认 Title：构造即自动 to_edge(UP)，默认 buff=0.5，标题自然置顶
        t = Title("Position", font_size=28)
        self.play(FadeIn(t), run_time=0.7)

        head = VGroup(
            Text("标题定位：", font=CN, font_size=22, color=BLUE_B),
            Text("to_edge", font=MONO, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.1).move_to(UP * 2.35)
        self.play(FadeIn(head), run_time=0.5)

        cap1 = VGroup(
            Text("构造即自动 ", font=CN, font_size=17, color=GOLD),
            Text("to_edge(UP)", font=MONO, font_size=17, color=GOLD),
            Text("，默认 buff=0.5", font=CN, font_size=17, color=GOLD),
        ).arrange(RIGHT, buff=0.05).move_to(UP * 1.6)
        self.play(FadeIn(cap1), run_time=0.6)

        # to_edge(UP, buff=0.12)：更贴紧上边缘
        t_small = Title("Position", font_size=28).to_edge(UP, buff=0.12)
        self.play(Transform(t, t_small), run_time=0.7)

        cap2 = VGroup(
            Text("to_edge(UP, buff=0.12)", font=MONO, font_size=17, color=TEAL),
            Text("：更贴顶", font=CN, font_size=17, color=TEAL),
        ).arrange(RIGHT, buff=0.05).move_to(UP * 0.75)
        self.play(FadeIn(cap2), run_time=0.6)

        # move_to 精确放到画面中部
        t_mid = t.copy().move_to(DOWN * 0.35)
        self.play(Transform(t, t_mid), run_time=0.7)

        cap3 = VGroup(
            Text("move_to(DOWN * 0.35)", font=MONO, font_size=17, color=GOLD),
            Text("：脱离边缘，精确放", font=CN, font_size=17, color=GOLD),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 1.2)
        self.play(FadeIn(cap3), run_time=0.6)

        # 自搭中文标题同样可定位
        zh = Text("中文标题", font=CN, font_size=30, color=BLUE_B).move_to(DOWN * 2.15)
        ul = Line(LEFT, RIGHT, color=BLUE_B, stroke_width=3).set_width(zh.width).next_to(zh, DOWN, buff=0.12)
        self.play(Write(zh), Create(ul), run_time=0.8)

        note = VGroup(
            Text("实测：", font=CN, font_size=14, color=YELLOW),
            Text("Title", font=MONO, font_size=14, color=YELLOW),
            Text(" 构造即 ", font=CN, font_size=14, color=YELLOW),
            Text("to_edge(UP)", font=MONO, font_size=14, color=YELLOW),
            Text("（默认 ", font=CN, font_size=14, color=YELLOW),
            Text("buff=0.5", font=MONO, font_size=14, color=YELLOW),
            Text("）；可改 buff 或 ", font=CN, font_size=14, color=YELLOW),
            Text("move_to", font=MONO, font_size=14, color=YELLOW),
            Text(" 精确放", font=CN, font_size=14, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 3.4)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(1.0)
