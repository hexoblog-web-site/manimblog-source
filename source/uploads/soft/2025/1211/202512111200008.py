from manim import *
import numpy as np


def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=19, color=YELLOW)
    s.next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)


class GlowingTracedPath(VMobject):
    """闪光轨迹：点列连成折线，沿路径渐变，再叠一个循环跑动的亮斑。"""

    def __init__(self, point_func, colors=(BLUE_C, TEAL, GREEN, YELLOW),
                 stroke_width=7, dissipating_time=None,
                 glow_speed=0.6, glow_width=15, **kwargs):
        super().__init__(**kwargs)
        self.point_func = point_func
        self.colors = list(colors)
        self.stroke_width = stroke_width
        self.dissipating_time = dissipating_time
        self.glow_speed = glow_speed
        self.glow_width = glow_width
        self.glow = VGroup(
            VMobject().set_stroke(WHITE, glow_width * 2, opacity=0.12),
            VMobject().set_stroke(WHITE, glow_width, opacity=0.30),
            VMobject().set_stroke(WHITE, glow_width * 0.35, opacity=1.0),
        )
        self.pts = []
        self.stamps = []
        self.elapsed = 0.0
        self.set_stroke(width=stroke_width)
        self.add_updater(self.update_path)

    def trim(self):
        """按时间截断：只保留最近 dissipating_time 秒的采样点。"""
        if self.dissipating_time is None:
            return
        cutoff = self.elapsed - self.dissipating_time
        k = 0
        while k < len(self.stamps) - 3 and self.stamps[k] < cutoff:
            k += 1
        if k:
            del self.pts[:k]
            del self.stamps[:k]

    def update_path(self, mob, dt):
        mob.elapsed += dt
        mob.pts.append(np.array(mob.point_func(), dtype=float))
        mob.stamps.append(mob.elapsed)
        mob.trim()
        if len(mob.pts) < 3:
            return
        mob.set_points_as_corners(mob.pts)
        mob.set_stroke(width=mob.stroke_width, opacity=0.85)
        mob.set_color_by_gradient(mob.colors)
        n = len(mob.pts)
        phase = (mob.elapsed * mob.glow_speed) % 1.0
        i = int(phase * (n - 1))
        half = max(3, n // 14)
        seg = mob.pts[max(0, i - half): i + half + 1]
        if len(seg) < 3:
            return
        flick = 0.72 + 0.28 * abs(np.sin(mob.elapsed * 5))
        for layer, w, op in zip(mob.glow,
                                (mob.glow_width * 2, mob.glow_width,
                                 mob.glow_width * 0.35),
                                (0.12, 0.30, 1.0)):
            layer.set_points_smoothly(seg)
            layer.set_stroke(width=w, opacity=op * flick)


class GlowTrailFade(Scene):
    def construct(self):
        self.add(head("轨迹消散：只留最近 1.5 秒", "dissipating_time = 1.5"))
        guide = DashedVMobject(
            Circle(radius=2.4, stroke_width=2, color=GREY_B), num_dashes=44)
        guide.set_stroke(opacity=0.55)
        theta = ValueTracker(0.0)

        def pos():
            return np.array([2.4 * np.cos(theta.get_value()),
                             2.4 * np.sin(theta.get_value()), 0.0])

        dot = always_redraw(lambda: Dot(pos(), color=WHITE, radius=0.09))
        halo = always_redraw(lambda: VGroup(*[
            Circle(radius=r, color=YELLOW, stroke_width=w)
            for r, w in ((0.28, 1.5), (0.18, 2.0), (0.11, 2.5))
        ]).move_to(pos()))
        trail = GlowingTracedPath(pos, stroke_width=7,
                                  dissipating_time=1.5, glow_speed=0.9)
        self.add(guide, trail, trail.glow, dot, halo)
        self.play(theta.animate.set_value(TAU * 2), run_time=7.0,
                  rate_func=linear)
        trail.clear_updaters()
        self.play(FadeIn(foot("超过 1.5 秒的点被丢掉，尾巴不会无限拉长")),
                  run_time=0.4)
        self.wait(1.2)
