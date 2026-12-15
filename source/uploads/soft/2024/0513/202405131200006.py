from manim import *
import math

CN = "STLiti"
MONO = "Consolas"


class GifSizeExplosion(Scene):
    """同一个 1.5 秒动画，切成四种输出的体积对照。"""

    def construct(self):
        title = VGroup(
            Text("gif", font=MONO, font_size=32, color=BLUE_B),
            Text(" 的体积是这么炸的", font=CN, font_size=32, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14)
        title.to_edge(UP, buff=0.38)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        # 实测字节数（1.5 秒动画：方形 Transform 成圆）
        rows = [
            ("mp4  480p15", 12419, TEAL),
            ("gif  480p15", 59894, ORANGE),
            ("gif  480p30", 105523, ORANGE),
            ("gif  1080p60", 1167110, RED_B),
        ]
        base_x = -3.4

        def width_of(v):
            """对数刻度：94 倍差距压成 1.0~6.1 的条长，否则最短那根看不见。"""
            return 0.85 + (math.log10(v) - 4.0) / 2.1 * 5.3

        bars = VGroup()
        y = 1.55
        for name, val, col in rows:
            w = width_of(val)
            lab = Text(name, font=MONO, font_size=19, color=col)
            lab.move_to(LEFT * 5.15 + UP * y, aligned_edge=LEFT)
            bar = Rectangle(width=w, height=0.40,
                            fill_opacity=0.85, stroke_width=0, color=col)
            bar.move_to(RIGHT * (base_x + w / 2) + UP * y)
            num = Text("%.0f KB" % (val / 1024.0), font=MONO, font_size=18, color=WHITE)
            num.next_to(bar, RIGHT, buff=0.15)
            g = VGroup(lab, bar, num)
            bars.add(g)
            y -= 0.95

        axis = Line(LEFT * 3.4 + UP * 2.05, LEFT * 3.4 + DOWN * 2.05,
                    color=GREY_B, stroke_width=2)
        self.play(Create(axis), run_time=0.4)
        for g in bars:
            self.play(FadeIn(g[0]), GrowFromEdge(g[1], LEFT), FadeIn(g[2]), run_time=0.55)

        ratio = Text("1080p60 的 gif 是 480p15 的 mp4 的 94 倍", font=CN,
                     font_size=21, color=RED_B)
        ratio.move_to(DOWN * 2.3)
        self.play(FadeIn(ratio, shift=UP * 0.1), run_time=0.6)

        tip = Text("条长走的是对数刻度，别拿眼睛直接量倍数", font=CN,
                   font_size=19, color=GREY_A)
        tip.to_edge(DOWN, buff=0.55)
        self.play(FadeIn(tip, shift=UP * 0.1), run_time=0.6)
        self.wait(2.4)
