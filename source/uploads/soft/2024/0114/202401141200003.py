# -*- coding: utf-8 -*-
"""031 场景0：移动焦点——元素坐标不变，只移动 camera.frame 的焦点。"""
from manim import *

CN = "STLiti"      # 中文说明专用中文字体
MONO = "Consolas"  # 纯英文/代码等宽字体


class ViewFocus(MovingCameraScene):
    def construct(self):
        self.camera.background_color = "#0d0d1a"
        frame = self.camera.frame

        title = VGroup(
            Text("相机视角控制 ① 移动焦点", font=CN, font_size=30,
                 color=YELLOW, warn_missing_font=False),
            Text("frame.animate.move_to", font=MONO, font_size=18,
                 color=WHITE, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.45)
        sub = VGroup(
            Text("元素的坐标始终没变，变化的是 ", font=CN, font_size=17,
                 color=GREY_B, warn_missing_font=False),
            Text("camera.frame", font=MONO, font_size=17, color=TEAL, warn_missing_font=False),
            Text(" 的中心", font=CN, font_size=17, color=GREY_B, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.06)
        note = VGroup(
            Text("实测：普通 Camera 没有 ", font=CN, font_size=16,
                 color=GREY_B, warn_missing_font=False),
            Text(".frame", font=MONO, font_size=16, color=RED, warn_missing_font=False),
            Text("，移动焦点必须用 MovingCameraScene", font=CN, font_size=16,
                 color=GREY_B, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.06)

        # 让说明文字固定在画面边缘，不随相机平移飘走
        for m, off in ((title, UP * 3.5), (sub, UP * 3.05), (note, DOWN * 3.5)):
            m.add_updater(lambda mob, o=off: mob.move_to(frame.get_center() + o))
            m.update()
        self.add(title, sub, note)

        sq = Square(side_length=2, color=RED, fill_opacity=0.45).shift(LEFT * 2.6)
        tri = Triangle(color=GREEN, fill_opacity=0.45).shift(RIGHT * 2.6)
        sq_g = VGroup(sq, Text("正方形", font=CN, font_size=18, color=RED,
                               warn_missing_font=False).next_to(sq, UP, buff=0.22))
        tri_g = VGroup(tri, Text("三角形", font=CN, font_size=18, color=GREEN,
                                 warn_missing_font=False).next_to(tri, UP, buff=0.22))
        group = VGroup(sq_g, tri_g)
        self.play(FadeIn(group), run_time=0.6)

        self.play(frame.animate.move_to(sq_g), run_time=1.0)
        self.wait(0.3)
        self.play(frame.animate.move_to(tri_g), run_time=1.0)
        self.wait(0.3)
        self.play(frame.animate.move_to(group), run_time=1.0)
        self.wait(0.8)
