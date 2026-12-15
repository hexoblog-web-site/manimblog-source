from manim import *

CN = "STLiti"
MONO = "Consolas"


class BgRectVsFill(Scene):
    """0.22.1 实跑：BackgroundRectangle 填充独立于文本 set_fill，需单独设置。"""

    def construct(self):
        title = VGroup(
            Text("背景矩形与填充：", font=CN, font_size=30, color=BLUE_B),
            Text("BackgroundRectangle", font=MONO, font_size=19, color=BLUE_B),
        ).arrange(RIGHT, buff=0.2).to_edge(UP, buff=0.45)
        self.play(FadeIn(title), run_time=0.6)

        txt = Text("填充设置", font=CN, font_size=46, color=WHITE)
        bg = BackgroundRectangle(txt, color=GOLD, fill_opacity=0.9, stroke_width=0)
        grp = VGroup(bg, txt).shift(LEFT * 3.6 + UP * 0.6)
        self.play(FadeIn(grp), run_time=0.7)
        self.wait(0.4)

        t1 = VGroup(
            Text("对文本 set_fill(RED)：", font=CN, font_size=17, color=GREY_B),
            Text("背景不变", font=CN, font_size=17, color=RED),
        ).arrange(RIGHT, buff=0.1).next_to(grp, DOWN, buff=0.35)
        self.play(FadeIn(t1), run_time=0.4)
        self.play(txt.animate.set_fill(RED), run_time=0.7)
        self.wait(0.4)

        self.play(bg.animate.set_fill(TEAL, 0.4), run_time=0.8)
        t2 = VGroup(
            Text("对 bg set_fill(TEAL, 0.4)：", font=CN, font_size=17, color=GREY_B),
            Text("背景才变", font=CN, font_size=17, color=TEAL),
        ).arrange(RIGHT, buff=0.1).next_to(t1, DOWN, buff=0.2)
        self.play(FadeIn(t2), run_time=0.4)
        self.wait(0.4)

        # 右侧：普通多边形填充作对照
        poly = RegularPolygon(n=6, fill_color=PURPLE, fill_opacity=0.7,
                              stroke_color=WHITE, stroke_width=3).scale(1.2).shift(RIGHT * 3.8)
        self.play(FadeIn(poly), run_time=0.6)
        plabel = VGroup(
            Text("普通 VMobject：", font=CN, font_size=17, color=GREY_B),
            Text("set_fill 直接生效", font=CN, font_size=17, color=TEAL),
        ).arrange(DOWN, buff=0.15).next_to(poly, DOWN, buff=0.4)
        self.play(FadeIn(plabel), run_time=0.4)
        self.wait(0.5)

        note = VGroup(
            Text("背景矩形是独立 VMobject，默认 ", font=CN, font_size=18, color=GREY_B),
            Text("fill_opacity=0.75", font=MONO, font_size=18, color=GOLD),
            Text("，要单独设。", font=CN, font_size=18, color=GREY_B),
        ).arrange(RIGHT, buff=0.1).move_to(DOWN * 3.1)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.6)
