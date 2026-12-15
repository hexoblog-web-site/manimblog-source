# -*- coding: utf-8 -*-
"""161-4 相机跟随：用 updater 让 frame 一直盯着 dot。"""
from manim import *

W0 = 14.2222
H0 = 8.0


def fix_to_screen(mob, screen_pos, scene):
    """把 mob 钉在屏幕上：随视野反比缩放 + 跟随视野中心。"""
    w0 = mob.width

    def upd(m):
        fr = scene.camera.frame
        r = fr.width / W0
        m.scale_to_fit_width(w0 * r)
        m.move_to(fr.get_center() + screen_pos * r)

    mob.add_updater(upd)
    return mob


class FollowDemo(MovingCameraScene):
    def construct(self):
        def curve(t):
            return np.array([t, 0.5 * t * t - 2, 0])

        path = ParametricFunction(curve, t_range=[-3, 3], color=BLUE,
                                  stroke_width=6)
        dot = Dot(color=YELLOW, radius=0.12).move_to(curve(-3))
        self.add(path, dot)

        tag = Text("相机盯着黄点走", font_size=26, color=YELLOW)
        fix_to_screen(tag, np.array([0, -3.1, 0]), self)
        self.add(tag)
        self.wait(0.6)

        # 先推近，否则视野太大，跟随看不出位移
        self.play(self.camera.frame.animate.set(width=6, height=3.375)
                  .move_to(curve(-3)), run_time=1.5)
        self.wait(0.5)

        # 关键：dot 每帧挪动时，frame 跟着挪（frame 不在场景里，
        # 只能挂在 dot 的 updater 上）
        def follow(m):
            self.camera.frame.move_to(m.get_center())

        dot.add_updater(follow)
        self.play(MoveAlongPath(dot, path), run_time=4.0, rate_func=linear)
        dot.clear_updaters()
        self.wait(0.6)

        # 拉远看全貌：整条抛物线
        tag2 = Text("拉远 frame，才看得见整条曲线", font_size=26, color=GREY_A)
        fix_to_screen(tag2, np.array([0, -3.1, 0]), self)
        self.play(FadeOut(tag), run_time=0.3)
        self.add(tag2)
        self.play(self.camera.frame.animate.set(width=W0, height=H0)
                  .move_to(ORIGIN), run_time=1.8)
        self.wait(1.4)
