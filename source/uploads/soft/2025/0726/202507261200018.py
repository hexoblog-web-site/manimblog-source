# -*- coding: utf-8 -*-
"""161-5 auto_zoom：一句调用把 frame 框到指定对象上。"""
from manim import *

W0 = 14.2222
H0 = 8.0


def fix_to_screen(mob, screen_pos, scene):
    """把 mob 钉在屏幕上：按视野宽高比反比缩放。"""
    w0 = mob.width

    def upd(m):
        fr = scene.camera.frame
        sx = fr.width / W0
        sy = fr.height / H0
        m.scale_to_fit_width(w0 * min(sx, sy))
        m.move_to(fr.get_center()
                  + np.array([screen_pos[0] * sx, screen_pos[1] * sy, 0]))

    mob.add_updater(upd)
    return mob


def hud(txt, color, scene):
    """带半透明底色的屏幕文字，避免压在图形上看不清。"""
    t = Text(txt, font_size=26, color=color)
    bg = BackgroundRectangle(t, fill_color=BLACK, fill_opacity=0.85,
                             buff=0.16)
    g = VGroup(bg, t)
    fix_to_screen(g, np.array([0, -3.55, 0]), scene)
    return g


class AutoZoomDemo(MovingCameraScene):
    def construct(self):
        ci = Circle(radius=1.4, color=BLUE, stroke_width=6).move_to([-4, 2, 0])
        sq = Square(side_length=2.4, color=GREEN, stroke_width=6)
        sq.move_to([3.5, -1.8, 0])
        tri = Triangle(color=ORANGE, stroke_width=6).scale(1.4)
        tri.move_to([4.4, 2.4, 0])
        for m in (ci, sq, tri):
            self.add(m)

        tag = hud("三个对象散在场景各处", GREY_A, self)
        self.add(tag)
        self.wait(1.3)

        self.play(self.camera.auto_zoom([ci], margin=2.8), run_time=1.9)
        t2 = hud("auto_zoom 框住圆", BLUE, self)
        self.add(t2)
        self.play(FadeOut(tag), FadeIn(t2), run_time=0.5)
        self.wait(1.3)

        self.play(self.camera.auto_zoom([sq, tri], margin=2.6), run_time=1.9)
        t3 = hud("再框住另外两个", GREEN, self)
        self.add(t3)
        self.play(FadeOut(t2), FadeIn(t3), run_time=0.5)
        self.wait(1.3)

        self.play(self.camera.auto_zoom([ci, sq, tri], margin=1.6),
                  run_time=1.9)
        t4 = hud("一次框住全部：只动 frame，不动对象", YELLOW, self)
        self.add(t4)
        self.play(FadeOut(t3), FadeIn(t4), run_time=0.5)
        self.wait(1.6)
