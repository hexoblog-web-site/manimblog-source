from manim import *

CN = "STLiti"
MONO = "Consolas"


class AnimationLifecycle(Scene):
    """0.22.1 实跑：一支动画的 begin -> interpolate -> finish -> clean_up。"""

    def construct(self):
        title = VGroup(
            Text("动画对象的四步", font=CN, font_size=30, color=BLUE_B),
            Text("begin -> interpolate -> finish -> clean_up", font=MONO,
                 font_size=17, color=BLUE_B),
        ).arrange(RIGHT, buff=0.22).to_edge(UP, buff=0.45)
        self.play(FadeIn(title), run_time=0.5)

        dot = Dot(color=YELLOW, radius=0.34).move_to([-4.5, 0.5, 0])
        self.play(FadeIn(dot), run_time=0.4)

        steps = [
            ("1  begin", "建起始副本，再调 interpolate(0)", TEAL),
            ("2  interpolate", "每帧一次，alpha 从 0 推进到 1", BLUE_B),
            ("3  finish", "调 interpolate(1)，恢复更新", GOLD),
            ("4  clean_up_from_scene", "回调 _on_finish，remover 才移除", RED_B),
        ]
        cards = VGroup()
        for en, cn, col in steps:
            y = 1.9 - len(cards) * 1.22
            bg = RoundedRectangle(
                width=7.4, height=0.96, corner_radius=0.1,
                stroke_color=col, stroke_width=1.4,
                fill_color=col, fill_opacity=0.08,
            ).move_to([1.9, y, 0])
            en_t = Text(en, font=MONO, font_size=17, color=col)
            cn_t = Text(cn, font=CN, font_size=14, color=GREY_B)
            pair = VGroup(en_t, cn_t).arrange(RIGHT, buff=0.2).move_to([1.9, y, 0])
            cards.add(VGroup(bg, pair))
        self.play(
            LaggedStart(*[FadeIn(c, shift=RIGHT * 0.25) for c in cards],
                        lag_ratio=0.16),
            run_time=1.8,
        )

        self.play(dot.animate.shift(RIGHT * 1.4), run_time=0.6)
        self.play(dot.animate.set_color(TEAL), run_time=0.4)
        self.play(FadeOut(dot), run_time=0.4)

        note = VGroup(
            Text("实测：", font=CN, font_size=14, color=YELLOW),
            Text("finish()", font=MONO, font_size=14, color=YELLOW),
            Text(" 内部还会再调一次 ", font=CN, font_size=14, color=YELLOW),
            Text("interpolate(1)", font=MONO, font_size=14, color=YELLOW),
            Text("，然后才 clean_up。", font=CN, font_size=14, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to([0, -3.05, 0])
        self.play(FadeIn(note), run_time=0.4)
        self.wait(0.8)
