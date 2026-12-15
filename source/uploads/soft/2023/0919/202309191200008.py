from manim import *

CN = "STLiti"
MONO = "Consolas"


class ConstructAndPlay(Scene):
    """construct 是动画主场；play 一次可接收多个动画，同帧同时播放。"""

    def construct(self):
        title = VGroup(
            Text("construct 与 play", font=CN, font_size=32, color=BLUE_B),
            Text("self.play(a, b, run_time=...)", font=MONO,
                 font_size=17, color=BLUE_B),
        ).arrange(RIGHT, buff=0.22).to_edge(UP, buff=0.5)
        self.play(FadeIn(title), run_time=0.5)

        a = Dot(color=BLUE_B, radius=0.28).move_to([-4.6, 1.5, 0])
        b = Dot(color=TEAL, radius=0.28).move_to([-4.6, 0.2, 0])
        self.play(FadeIn(a), FadeIn(b), run_time=0.6)
        self.play(a.animate.shift(RIGHT * 3.2), b.animate.shift(RIGHT * 5.2),
                  run_time=1.0)

        card = RoundedRectangle(
            width=6.6, height=1.9, corner_radius=0.12,
            stroke_color=GOLD, stroke_width=1.6,
            fill_color=GOLD, fill_opacity=0.08,
        ).move_to([3.1, -1.9, 0])
        lines = VGroup(
            VGroup(
                Text("同时播放：", font=CN, font_size=18, color=GOLD),
                Text("FadeIn(a), FadeIn(b)", font=MONO,
                     font_size=16, color=GOLD),
            ).arrange(RIGHT, buff=0.08),
            VGroup(
                Text("统一参数：", font=CN, font_size=18, color=GOLD),
                Text("run_time=0.6", font=MONO,
                     font_size=16, color=GOLD),
            ).arrange(RIGHT, buff=0.08),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([3.1, -1.9, 0])
        self.play(FadeIn(VGroup(card, lines)), run_time=0.6)

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=GREY_B),
            Text("play", font=MONO, font_size=15, color=GREY_B),
            Text(" 的 kwargs 会传给顶层动画；", font=CN,
                 font_size=15, color=GREY_B),
            Text("run_time", font=MONO, font_size=15, color=GREY_B),
            Text(" 统一收尾。", font=CN, font_size=15, color=GREY_B),
        ).arrange(RIGHT, buff=0.02).move_to([0, -3.35, 0])
        self.play(FadeIn(note), run_time=0.4)
        self.wait(1.0)
