# -*- coding: utf-8 -*-
# 176 例三：不用 updater，用关键帧手动运镜
# 渲染：manim -qh -r 1920,1080 --fps 60 <本文件> CameraKeyframes

from manim import *
import numpy as np


def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)


class CameraKeyframes(MovingCameraScene):
    def construct(self):
        self.add(head("推、移、拉：用关键帧手动运镜", "camera.frame.animate"))
        plane = NumberPlane(x_range=[-14, 14, 1], y_range=[-8, 8, 1],
                            background_line_style={"stroke_opacity": 0.35,
                                                   "stroke_color": GREY_B})

        # 一条波浪线 + 三个要看的点
        curve = ParametricFunction(
            lambda t: np.array([t, 1.8 * np.sin(t / 1.6), 0]),
            t_range=[-12, 12], color=BLUE)
        marks = VGroup(*[
            VGroup(
                Dot(np.array([x, 1.8 * np.sin(x / 1.6), 0]), color=ORANGE, radius=0.11),
                Text(f"({x}, {1.8 * np.sin(x / 1.6):.1f})", font="Consolas",
                     font_size=22, color=YELLOW).next_to(
                    np.array([x, 1.8 * np.sin(x / 1.6), 0]), UP, buff=0.28))
            for x in (-8, 0, 8)
        ])

        self.play(Create(plane), run_time=1.4)
        self.play(Create(curve), run_time=2.0)
        self.play(FadeIn(marks), run_time=0.8)
        self.play(FadeIn(foot("全景：三个点分布在一整条波浪线上")), run_time=0.6)
        self.wait(1.0)

        self.camera.frame.save_state()
        targets = [marks[0][0].get_center(), marks[1][0].get_center(), marks[2][0].get_center()]

        # 推近第一个点
        self.play(self.camera.frame.animate.scale(0.45).move_to(targets[0]), run_time=1.6)
        self.wait(0.8)
        # 保持倍率平移
        self.play(self.camera.frame.animate.move_to(targets[1]), run_time=2.2)
        self.wait(0.8)
        self.play(self.camera.frame.animate.move_to(targets[2]), run_time=2.2)
        self.wait(0.8)
        # 拉回全景
        self.play(Restore(self.camera.frame), run_time=1.6)
        self.play(FadeIn(foot("推近、平移、拉回，全靠 frame.animate 串起来")), run_time=0.5)
        self.wait(1.4)
