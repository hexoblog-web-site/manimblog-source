from manim import *
import numpy as np

CN = "STLiti"
MONO = "Consolas"


def cos_curve(x):
    return np.cos(x) + 0.5 * np.cos(7 * x) + (1 / 7) * np.cos(14 * x)


class FullLinkage(Scene):
    """综合联动：ValueTracker 驱动沿曲线运动的点与实时读数，再用 LaggedStart / AnimationGroup / Succession 编排。"""

    def construct(self):
        title = VGroup(
            Text("综合联动：", font=CN, font_size=28, color=BLUE_B),
            Text("tracker + updater + ", font=MONO, font_size=17, color=BLUE_B),
            Text("编排", font=CN, font_size=26, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        graph = FunctionGraph(cos_curve, x_range=[-3, 3, 0.01], color=TEAL)
        self.play(Create(graph), run_time=1.2)

        t = ValueTracker(0)
        dot = Dot(color=RED_B, radius=0.1)
        trail = TracedPath(dot.get_center, stroke_color=YELLOW, stroke_width=3)

        def dot_update(m):
            x = -3 + 6 * t.get_value()
            m.move_to([x, cos_curve(x), 0])

        dot.add_updater(dot_update)

        readout = VGroup(
            Text("进度：", font=CN, font_size=20, color=WHITE),
            Text("0.00", font=MONO, font_size=22, color=WHITE),
        ).arrange(RIGHT, buff=0.1).move_to(DOWN * 2.0)

        cache = {"val": None}

        def readout_update(m):
            # 只在进度变化时重建 Text；几何与轨迹仍每帧更新。
            val = round(t.get_value() * 10) / 10
            if val == cache["val"]:
                return
            cache["val"] = val
            m.become(
                VGroup(
                    Text("进度：", font=CN, font_size=20, color=WHITE),
                    Text("%.1f" % val, font=MONO, font_size=22, color=WHITE),
                ).arrange(RIGHT, buff=0.1).move_to(DOWN * 2.0)
            )

        readout.add_updater(readout_update)
        dot.update()
        self.add(trail, dot, readout)

        # 错峰出现三条说明
        labels = VGroup(*[
            Text(s, font=CN, font_size=18, color=c).to_corner(UL, buff=0.9).shift(DOWN * i * 0.42)
            for i, (s, c) in enumerate([
                ("数值源：ValueTracker", GOLD),
                ("跟随者：add_updater", TEAL),
                ("编排：LaggedStart", RED_B),
            ])
        ])
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.4) for l in labels], lag_ratio=0.3),
                  run_time=1.6)

        self.play(t.animate.set_value(1), run_time=3.0, rate_func=linear)
        self.play(
            AnimationGroup(
                graph.animate.set_color(BLUE_B),
                dot.animate.set_color(GOLD),
                lag_ratio=0,
            ),
            run_time=0.8,
        )
        self.play(Succession(*[FadeOut(l) for l in labels]), run_time=0.9)
        self.wait(0.4)

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=YELLOW),
            Text("ValueTracker", font=MONO, font_size=13, color=YELLOW),
            Text(" 只提供数值，几何与文字全部由 ", font=CN, font_size=15, color=YELLOW),
            Text("updater", font=MONO, font_size=13, color=YELLOW),
            Text(" 每帧重算。", font=CN, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 2.85)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.0)
