# -*- coding: utf-8 -*-
"""play 与 wait 拼出总时长；再列三个 run_time / rate_func 的边界。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


X0, S = -4.6, 1.9


def bx(v):
    if v <= 1.5:
        return X0 + v * S
    if v <= 2.5:
        return X0 + 1.5 * S
    return X0 + 1.5 * S + (v - 2.5) * S


class PaceAndWait(Scene):
    def construct(self):
        title = cn("play 与 wait：总时长是拼出来的", 28).to_edge(UP, buff=0.32)
        self.play(FadeIn(title), run_time=0.5)

        track = Line([X0 - 0.2, 1.55, 0], [X0 + 3.3 * S + 0.25, 1.55, 0],
                     stroke_width=2, color=GRAY_B)
        segs = [(1.5, "play 1.5s", BLUE), (1.0, "wait 1.0s", GRAY_D),
                (0.8, "play 0.8s", TEAL)]
        bars, labels, x = VGroup(), VGroup(), X0
        for dur, txt, col in segs:
            r = Rectangle(width=dur * S, height=0.9, stroke_width=2,
                          stroke_color=col, fill_color=col, fill_opacity=0.55)
            r.move_to([x + dur * S / 2, -0.25, 0])
            lb = mono(txt, 17, WHITE)
            lb.move_to([x + dur * S / 2, -0.25, 0])
            bars.add(r)
            labels.add(lb)
            x += dur * S

        tm = ValueTracker(0)
        head = always_redraw(lambda: Line([bx(tm.get_value()), -0.72, 0],
                                          [bx(tm.get_value()), 2.05, 0],
                                          stroke_width=2, color=YELLOW,
                                          stroke_opacity=0.8))
        ball = always_redraw(lambda: Dot([bx(tm.get_value()), 1.55, 0],
                                         radius=0.15, color=YELLOW))
        self.add(tm, head, ball, track)
        self.play(FadeIn(track), run_time=0.4)

        c0 = cap("play(1.5s) / wait(1.0s) / play(0.8s)",
                 "wait 期间小球停在原地：画面不动，但时间照走")
        self.play(FadeIn(c0), run_time=0.4)

        self.play(GrowFromEdge(bars[0], LEFT), FadeIn(labels[0]),
                  tm.animate(run_time=1.5).set_value(1.5))
        self.play(GrowFromEdge(bars[1], LEFT), FadeIn(labels[1]),
                  tm.animate(run_time=1.0).set_value(2.5))
        self.play(GrowFromEdge(bars[2], LEFT), FadeIn(labels[2]),
                  tm.animate(run_time=0.8).set_value(3.3))
        total = cn("1.5 + 1.0 + 0.8 = 3.3 秒", 22, YELLOW)
        total.move_to([X0 + 3.3 * S / 2, -1.3, 0])
        self.play(FadeIn(total), run_time=0.5)
        self.wait(0.8)

        stage1 = VGroup(track, bars, labels, total)
        head.clear_updaters()
        ball.clear_updaters()
        self.play(FadeOut(stage1), FadeOut(head), FadeOut(ball),
                  FadeOut(c0), run_time=0.6)

        hd = cn("三个边界，源码里是这样处理的", 24, TEAL_C).move_to([0, 2.55, 0])
        rows = [("run_time = -1", "Animation 的 setter 直接抛 ValueError"),
                ("run_time = 0.001", "短于一帧，被抬到 1/60 s 并告警"),
                ("rate_func(1.2)", "unit_interval 截断成 1，不会外推")]
        items = VGroup(hd)
        for k, (code, txt) in enumerate(rows):
            y = 1.55 - k * 1.2
            items.add(mono(code, 19, YELLOW).move_to([-3.6, y, 0],
                                                     aligned_edge=RIGHT))
            items.add(cn(txt, 18, WHITE).move_to([-3.2, y, 0],
                                                 aligned_edge=LEFT))
        self.play(FadeIn(items), run_time=0.7)

        c1 = cap("validate_run_time / unit_interval",
                 "越界的 run_time 和 t 都会被源码修正，不会静默出错", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(2.0)
