from manim import *

CN = "STLiti"
MONO = "Consolas"


class ConcaveAndButton(Scene):
    """负半径得到凹角；正半径的圆角矩形拿来当按钮底。"""

    def construct(self):
        title = VGroup(
            Text("圆角矩形", font=CN, font_size=30, color=BLUE_B),
            Text(" 还能反过来凹", font=CN, font_size=30, color=BLUE_B),
        ).arrange(RIGHT, buff=0.1)
        title.to_edge(UP, buff=0.32)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        neg = RoundedRectangle(width=5.2, height=3.0, corner_radius=-0.6,
                               color=PINK)
        neg.move_to(UP * 0.65)
        self.play(Create(neg), run_time=1.0)
        nl = Text("corner_radius=-0.6", font=MONO, font_size=19, color=PINK)
        nl.next_to(neg, DOWN, buff=0.5)
        nn = Text("负值：拐角往内凹，像邮票的齿", font=CN, font_size=19, color=GREY_A)
        nn.next_to(nl, DOWN, buff=0.16)
        self.play(FadeIn(nl), FadeIn(nn), run_time=0.6)

        # 第二幕：当按钮底
        self.play(FadeOut(neg), FadeOut(nl), FadeOut(nn), run_time=0.6)
        self.play(FadeOut(title), run_time=0.5)

        title2 = VGroup(
            Text("RoundedRectangle", font=MONO, font_size=30, color=BLUE_B),
            Text(" 当按钮背景", font=CN, font_size=30, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14)
        title2.to_edge(UP, buff=0.32)
        self.play(FadeIn(title2, shift=DOWN * 0.2), run_time=0.6)

        btn = RoundedRectangle(width=5.0, height=1.5, corner_radius=0.3,
                               color=BLUE, fill_color=BLUE, fill_opacity=0.85,
                               stroke_width=2)
        btn.move_to(UP * 0.95)
        label = Text("点个赞吧", font=CN, font_size=40, color=WHITE)
        label.move_to(btn.get_center())
        self.play(FadeIn(btn, scale=0.9), FadeIn(label), run_time=0.8)

        shadow = RoundedRectangle(width=5.0, height=1.5, corner_radius=0.3,
                                  color=GREY_D, fill_color=GREY_D,
                                  fill_opacity=0.35, stroke_width=0)
        shadow.move_to(UP * 0.62 + RIGHT * 0.1)
        shadow.set_z_index(-1)
        self.play(FadeIn(shadow), run_time=0.5)

        code = Text("RoundedRectangle(width=5.0, height=1.5, corner_radius=0.3)",
                    font=MONO, font_size=16, color=GREY_A)
        code.move_to(DOWN * 0.65)
        self.play(FadeIn(code), run_time=0.6)

        tip = Text("圆角半径取高度的 1/5 左右，看起来最像按钮",
                   font=CN, font_size=19, color=YELLOW)
        tip.move_to(DOWN * 1.55)
        self.play(FadeIn(tip, shift=UP * 0.1), run_time=0.6)
        self.wait(2.4)
