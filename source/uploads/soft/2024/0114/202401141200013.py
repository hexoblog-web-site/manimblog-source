# -*- coding: utf-8 -*-
"""031 场景3：追踪物体——frame.add_updater 跟随沿正弦曲线运动的点。"""
from manim import *
import numpy as np

CN = "STLiti"
MONO = "Consolas"
BASE_W = 14.222222222222221


class ViewFollow(MovingCameraScene):
    def construct(self):
        self.camera.background_color = "#0d0d1a"
        frame = self.camera.frame

        title = VGroup(
            Text("相机视角控制 ④ 追踪物体", font=CN, font_size=30,
                 color=YELLOW, warn_missing_font=False),
            Text("frame.add_updater", font=MONO, font_size=19,
                 color=WHITE, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.45)
        sub = VGroup(
            Text("焦点锁在运动物体上：感觉是 ", font=CN, font_size=16,
                 color=GREY_B, warn_missing_font=False),
            Text("MoveAlongPath", font=MONO, font_size=16, color=TEAL, warn_missing_font=False),
            Text(" 的曲线在后退", font=CN, font_size=16,
                 color=GREY_B, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.06)
        note = VGroup(
            Text("实测：跟随必须继承 ", font=CN, font_size=15,
                 color=GREY_B, warn_missing_font=False),
            Text("MovingCameraScene", font=MONO, font_size=15,
                 color=GREEN, warn_missing_font=False),
            Text("，普通 Scene 的相机没有 frame", font=CN, font_size=15,
                 color=GREY_B, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.06)

        base = [(title, UP * 3.5), (sub, UP * 3.05), (note, DOWN * 3.5)]
        for m, off in base:
            src = m.copy()

            def upd(mob, o=off, s=src):
                k = frame.width / BASE_W
                mob.become(s).scale(k).move_to(frame.get_center() + o * k)

            m.add_updater(upd)
            m.update()
        self.add(title, sub, note)

        graph = FunctionGraph(lambda x: np.sin(x), x_range=[-3, 3], color=TEAL)
        dot = Dot(graph.get_start(), color=RED, radius=0.12)
        self.play(FadeIn(VGroup(graph, dot)), run_time=0.6)

        frame.save_state()
        self.play(frame.animate.scale(0.55).move_to(dot), run_time=1.0)

        def follow(mob):
            mob.move_to(dot.get_center())

        frame.add_updater(follow)
        self.play(MoveAlongPath(dot, graph), rate_func=linear, run_time=3.0)
        frame.remove_updater(follow)
        self.play(Restore(frame), run_time=1.0)
        self.wait(0.6)
