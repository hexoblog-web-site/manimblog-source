from manim import *
import numpy as np


def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=19, color=YELLOW)
    s.next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)


def heart_pos(t, center, scale=0.125):
    x = 16 * np.sin(t) ** 3
    y = (13 * np.cos(t) - 5 * np.cos(2 * t)
         - 2 * np.cos(3 * t) - np.cos(4 * t))
    return center + np.array([x * scale, y * scale, 0.0])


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


class GlowSpeedCompare(Scene):
    def construct(self):
        self.add(head("闪光频率对比", "glow_speed = 0.7 / 2.4"))
        cl = LEFT * 3.4 + DOWN * 0.15
        cr = RIGHT * 3.4 + DOWN * 0.15
        for c in (cl, cr):
            outline = ParametricFunction(
                lambda t, c=c: heart_pos(t, c),
                t_range=[0, TAU, 0.02], color=GREY_D, stroke_width=2)
            self.add(outline.set_stroke(opacity=0.35))

        ph_l = ValueTracker(0.0)
        ph_r = ValueTracker(0.0)

        def dot_at(center, tracker):
            return always_redraw(lambda: Dot(
                heart_pos(tracker.get_value(), center),
                color=WHITE, radius=0.08))

        dot_l = dot_at(cl, ph_l)
        dot_r = dot_at(cr, ph_r)
        trail_l = GlowingTracedPath(lambda: heart_pos(ph_l.get_value(), cl),
                                    stroke_width=6, glow_speed=0.7)
        trail_r = GlowingTracedPath(lambda: heart_pos(ph_r.get_value(), cr),
                                    stroke_width=6, glow_speed=2.4)
        lab_l = Text("glow_speed = 0.7", font="Consolas", font_size=20,
                     color=GREY_A).move_to(cl + UP * 2.45)
        lab_r = Text("glow_speed = 2.4", font="Consolas", font_size=20,
                     color=GREY_A).move_to(cr + UP * 2.45)
        self.add(lab_l, lab_r, trail_l, trail_l.glow, trail_r, trail_r.glow,
                 dot_l, dot_r)
        self.play(ph_l.animate.set_value(TAU), ph_r.animate.set_value(TAU),
                  run_time=7.0, rate_func=linear)
        trail_l.clear_updaters()
        trail_r.clear_updaters()
        self.play(FadeIn(foot("glow_speed 越大，亮斑跑完一圈越快")),
                  run_time=0.4)
        self.wait(1.2)
