# -*- coding: utf-8 -*-
# updater 实现镜头跟随
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> FollowDemo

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


class FollowDemo(MovingCameraScene):
    def construct(self):
        frame = self.camera.frame
        h = frame.height
        title = Text("相机跟随移动对象", font=CN, font_size=30, color=YELLOW)
        fix_to_screen(title, self, UP * (h / 2 - 0.55))
        self.add(title)

        # 一条波浪轨迹 + 沿轨迹跑的小点
        t = np.linspace(-3, 3, 60)
        pts = [np.array([x, 0.8 * np.sin(x * 1.4), 0]) for x in t]
        path = VMobject(color=GREY_B, stroke_width=3).set_points_smoothly(pts)
        dot = Dot(pts[0], radius=0.14, color=RED)
        self.add(path, dot)

        self.wait(0.4)
        # 先拉近取景框，再用 updater 让 frame 每帧对准 dot
        self.play(frame.animate.set_width(6), run_time=1.0)
        frame.add_updater(lambda m: m.move_to(dot.get_center()))
        self.play(MoveAlongPath(dot, path), run_time=5.0, rate_func=linear)
        frame.clear_updaters()
        self.wait(0.4)
        self.play(frame.animate.set_width(14.2).move_to(ORIGIN), run_time=1.2)
        self.wait(0.5)
