# -*- coding: utf-8 -*-
# frame.rotate 无效的源码级演示
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> RotateTruthDemo

from manim import *

CN = "Microsoft YaHei"


def fix_to_screen(mobject, scene, screen_pos):
    frame = scene.camera.frame
    w0 = frame.width
    base_w = mobject.width
    mobject.add_updater(
        lambda m: m.set_width(base_w * frame.width / w0)
                   .move_to(frame.get_center() + screen_pos * frame.width / w0))
    return mobject


class RotateTruthDemo(MovingCameraScene):
    def construct(self):
        frame = self.camera.frame
        h = frame.height
        title = Text("想倾斜画面，转对象而不是转 frame", font=CN,
                     font_size=26, color=YELLOW)
        fix_to_screen(title, self, UP * (h / 2 - 0.55))
        note = Text("相机投影只用 frame 的 center / width / height",
                    font=CN, font_size=17, color=GREY_B)
        fix_to_screen(note, self, DOWN * (h / 2 - 0.9))
        self.add(title, note)

        # 第一步：转 camera.frame —— 画面纹丝不动
        piece = VGroup(
            NumberPlane(x_range=[-3, 3, 1], y_range=[-2, 2, 1],
                        background_line_style={"stroke_opacity": 0.35}),
            Arrow(LEFT * 2.5, RIGHT * 2.5, color=BLUE, stroke_width=7),
        )
        self.add(piece)
        tag1 = Text("① 转 frame：画面没变化", font=CN,
                    font_size=20, color=RED).shift(UP * 2.6)
        self.add(tag1)
        self.wait(0.4)
        self.play(frame.animate.rotate(PI / 4), run_time=1.4)
        self.wait(0.6)

        # 第二步：转对象本身 —— 画面真的倾斜
        self.remove(tag1)
        tag2 = Text("② 转对象：画面真的倾斜了", font=CN,
                    font_size=20, color=GREEN).shift(UP * 2.6)
        self.add(tag2)
        self.play(piece.animate.rotate(PI / 4), run_time=1.6)
        self.wait(0.6)
        self.play(piece.animate.rotate(-PI / 4), run_time=1.2)
        self.wait(0.5)
