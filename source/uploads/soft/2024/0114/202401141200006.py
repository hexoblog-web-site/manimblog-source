# -*- coding: utf-8 -*-
"""031 场景1：改变视野——frame.set(width=...) 缩放，含普通相机缓存坑的实测提示。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"
BASE_W = 14.222222222222221  # 0.22.1 默认 frame 宽度


class ViewZoom(MovingCameraScene):
    def construct(self):
        self.camera.background_color = "#0d0d1a"
        frame = self.camera.frame

        title = VGroup(
            Text("相机视角控制 ② 改变视野", font=CN, font_size=30,
                 color=YELLOW, warn_missing_font=False),
            Text("frame.set(width=...)", font=MONO, font_size=18,
                 color=WHITE, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.45)
        sub = VGroup(
            Text("物体大小没变，变化的是 ", font=CN, font_size=16,
                 color=GREY_B, warn_missing_font=False),
            Text("frame.width", font=MONO, font_size=16, color=TEAL, warn_missing_font=False),
            Text("（相机到物体的距离）", font=CN, font_size=16,
                 color=GREY_B, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.06)
        note1 = VGroup(
            Text("实测：set(width=w/2) -> ", font=CN, font_size=15,
                 color=GREY_B, warn_missing_font=False),
            Text("7.11 x 4.00", font=MONO, font_size=15, color=GREEN, warn_missing_font=False),
            Text(" 等比缩放", font=CN, font_size=15, color=GREY_B, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.06)
        note2 = VGroup(
            Text("普通 Scene 中途改 frame_width 不生效，需 ", font=CN, font_size=14,
                 color=GREY_B, warn_missing_font=False),
            Text("pixel_array_to_cairo_context.clear()", font=MONO, font_size=13,
                 color=RED, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.06)

        # 视野缩放时让说明文字保持同样的屏幕大小与位置
        specs = [(title, UP * 3.5), (sub, UP * 3.02),
                 (note1, DOWN * 3.15), (note2, DOWN * 3.55)]
        for m, off in specs:
            src = m.copy()

            def upd(mob, o=off, s=src):
                k = frame.width / BASE_W
                mob.become(s).scale(k).move_to(frame.get_center() + o * k)

            m.add_updater(upd)
            m.update()
        self.add(title, sub, note1, note2)

        sq = Square(side_length=2.5, color=BLUE, fill_opacity=0.4)
        cross = VGroup(
            Line(LEFT * 1.4, RIGHT * 1.4, color=GREY_B, stroke_width=1.5),
            Line(DOWN * 1.4, UP * 1.4, color=GREY_B, stroke_width=1.5),
        )
        box = VGroup(sq, cross, Text("物体不动", font=CN, font_size=20,
                                    color=WHITE, warn_missing_font=False).next_to(sq, DOWN, buff=0.25))
        self.play(FadeIn(box), run_time=0.6)

        frame.save_state()
        self.play(frame.animate.set(width=7.11), run_time=1.1)   # 放大约 2 倍
        self.wait(0.4)
        self.play(frame.animate.set(width=28.44), run_time=1.3)  # 缩小约 2 倍
        self.wait(0.4)
        self.play(Restore(frame), run_time=1.0)
        self.wait(0.8)
