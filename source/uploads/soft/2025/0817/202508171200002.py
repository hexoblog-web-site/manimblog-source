# -*- coding: utf-8 -*-
# 聚焦与复位：frame 平移缩放
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> FocusDemo

from manim import *

CN = "Microsoft YaHei"


def fix_to_screen(mobject, scene, screen_pos):
    """让文字固定在屏幕：抵消 camera.frame 的平移与缩放。"""
    frame = scene.camera.frame
    w0 = frame.width
    base_w = mobject.width
    mobject.add_updater(
        lambda m: m.set_width(base_w * frame.width / w0)
                   .move_to(frame.get_center() + screen_pos * frame.width / w0))
    return mobject


class FocusDemo(MovingCameraScene):
    def construct(self):
        frame = self.camera.frame
        h = frame.height
        title = Text("聚焦与复位", font=CN, font_size=30, color=YELLOW)
        fix_to_screen(title, self, UP * (h / 2 - 0.55))
        note = Text("镜头推近圆形，再一键回到全景", font=CN,
                    font_size=20, color=GREY_B)
        fix_to_screen(note, self, DOWN * (h / 2 - 0.9))
        self.add(title, note)

        c = Circle(radius=1.1, color=BLUE, stroke_width=8).shift(LEFT * 3)
        s = Square(side_length=2.2, color=RED, stroke_width=8).shift(RIGHT * 3)
        self.add(c, s)
        self.wait(0.5)

        frame.save_state()
        self.play(frame.animate.set_width(4).move_to(c), run_time=1.8)
        self.wait(0.6)
        self.play(frame.animate.set_width(4).move_to(s), run_time=1.6)
        self.wait(0.6)
        self.play(Restore(frame), run_time=1.8)
        self.wait(0.6)
