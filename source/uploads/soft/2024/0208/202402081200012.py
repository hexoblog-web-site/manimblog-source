from manim import *

CN = "STLiti"
MONO = "Consolas"


class AnimateShift(Scene):
    """0.22.1 实跑：animate.shift 只生成动画目标，self.play 才播放，不立即改自身坐标。"""

    def construct(self):
        title = VGroup(
            Text("动画平移：", font=CN, font_size=31, color=BLUE_B),
            Text("self.play(obj.animate.shift(...))", font=MONO, font_size=19, color=BLUE_B),
        ).arrange(RIGHT, buff=0.18).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        ball = Circle(radius=0.6, fill_color=GOLD, fill_opacity=0.85, stroke_width=2).shift(LEFT * 5)
        path = DashedLine(LEFT * 5 + DOWN * 0.85, RIGHT * 5 + DOWN * 0.85,
                          color=GREY_B, stroke_width=1.5)
        self.play(FadeIn(ball), run_time=0.35)
        self.play(Create(path), run_time=0.5)
        self.play(ball.animate.shift(RIGHT * 10), run_time=1.6)
        self.play(ball.animate.shift(UP * 2.1), run_time=0.85)

        cap = VGroup(
            Text("animate.shift 先建动画目标，", font=CN, font_size=15, color=GREY_B),
            Text("self.play", font=MONO, font_size=15, color=TEAL),
            Text(" 才真正移动。", font=CN, font_size=15, color=GREY_B),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 3.0)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(1.5)
