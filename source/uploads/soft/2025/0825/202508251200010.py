# -*- coding: utf-8 -*-
"""给曲线分段加相位差，亮点沿曲线流动。"""
from manim import *
import numpy as np

CN = "STLiti"
MONO = "Consolas"
CYAN = "#4aa8ff"
MINT = "#5ee0b0"
AMBER = "#ffc857"
DIM = "#8a93b0"
BG = "#0d1018"


def head(cn, en):
    t = Text(cn, font=CN, font_size=26).to_edge(UP, buff=0.35)
    s = Text(en, font=MONO, font_size=16, color=CYAN)
    s.next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font=CN, font_size=19, color=AMBER).to_edge(DOWN)


class GlowFlow(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(head("让光沿着线跑起来",
                      "phase offset per layer  →  flowing glow"))

        tracker = ValueTracker(0.0)
        curve = ParametricFunction(
            lambda t: np.array([
                -4.2 + 8.4 * t,
                1.2 * np.sin(TAU * 1.5 * t),
                0,
            ]),
            t_range=[0, 1],
            use_smoothing=True,
        )
        core = curve.copy().set_stroke(color="#d5ecff", width=3.5,
                                       opacity=1.0)

        def make_glow():
            t = tracker.get_value()
            g = VGroup()
            for i in range(16):
                u = i / 15
                seg_len = 0.16
                a = max(0.0, u - seg_len / 2)
                b = min(1.0, u + seg_len / 2)
                piece = ParametricFunction(
                    lambda p, lo=a, hi=b: np.array([
                        -4.2 + 8.4 * (lo + (hi - lo) * p),
                        1.2 * np.sin(TAU * 1.5 * (lo + (hi - lo) * p)),
                        0,
                    ]),
                    t_range=[0, 1],
                    use_smoothing=True,
                )
                # 高斯型亮度包络，中心在 u0，沿曲线移动
                u0 = (t * 0.18) % 1.0
                d = min(abs(u - u0), 1 - abs(u - u0))
                env = np.exp(-((d / 0.13) ** 2))
                piece.set_stroke(color="#3d9bff",
                                 width=6 + 26 * env,
                                 opacity=0.05 + 0.45 * env)
                g.add(piece)
            return g

        glow = always_redraw(make_glow)
        self.add(glow, core)

        lab = Text("每段一个相位，亮点沿曲线移动", font=CN,
                   font_size=18, color=MINT).move_to([0, -1.85, 0])
        self.add(lab)
        self.play(tracker.animate.set_value(7.0), run_time=6.0,
                  rate_func=linear)
        self.play(FadeIn(foot("整条一起亮叫脉冲；带相位差才叫流光")),
                  run_time=0.4)
        self.wait(0.8)
