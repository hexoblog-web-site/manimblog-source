# -*- coding: utf-8 -*-
"""SpiralIn：scale_factor 放大起点偏移，fade_in_fraction 控制淡入占比。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def trio(sc=0.8):
    c = Circle(radius=0.46, color=GREEN_C, fill_opacity=1)
    s = Square(side_length=0.78, color=BLUE_D, fill_opacity=1)
    t = Triangle(color=RED_D, fill_opacity=1).scale(0.5)
    return VGroup(c, s, t).arrange(RIGHT, buff=0.26).scale(sc)


class SpiralFactor(Scene):
    def construct(self):
        title = cn("SpiralIn：起点是终点往外推若干倍", 28).to_edge(UP, buff=0.4)
        sub = Text("initial = final + (final - center) * scale_factor",
                   font="Consolas", font_size=16, color=GREY_B)
        sub.next_to(title, DOWN, buff=0.14)
        self.add(title, sub)

        ks = [1.2, 2.6, 4.2]
        xs = [-3.6, 0.0, 3.6]
        groups, tags, anims = VGroup(), VGroup(), []
        for k, x in zip(ks, xs):
            g = trio(0.75).move_to(RIGHT * x + DOWN * 0.45)
            anims.append(SpiralIn(g, scale_factor=k))
            groups.add(g)
            tg = Text("k=%.1f" % k, font="Consolas", font_size=16, color=TEAL)
            tg.move_to(RIGHT * x + DOWN * 2.05)
            tags.add(tg)
        self.add(groups, tags)

        tip = cn("先看起点：k 越大，起点被推得越远", 18, YELLOW)
        tip.to_edge(DOWN, buff=0.35)
        self.play(FadeIn(tip), run_time=0.4)
        self.wait(1.2)

        tip2 = cn("飞入时绕组心转一整圈，再自转抵消朝向", 18, YELLOW)
        tip2.to_edge(DOWN, buff=0.35)
        self.play(FadeOut(tip), run_time=0.25)
        self.play(FadeIn(tip2), run_time=0.25)
        self.play(*anims, run_time=3.2)
        self.wait(0.6)

        self.play(FadeOut(tip2), FadeOut(groups), FadeOut(tags), run_time=0.5)
        note = cn("fade_in_fraction：飞行前段用多久把不透明度补满", 17, YELLOW)
        note.to_edge(DOWN, buff=0.35)
        ga = trio(0.95).move_to(LEFT * 3.3 + DOWN * 0.3)
        gb = trio(0.95).move_to(RIGHT * 3.3 + DOWN * 0.3)
        la = Text("fade_in_fraction=0.1", font="Consolas", font_size=16,
                  color=GREEN).next_to(ga, DOWN, buff=0.5)
        lb = Text("fade_in_fraction=0.9", font="Consolas", font_size=16,
                  color=ORANGE).next_to(gb, DOWN, buff=0.5)
        self.add(la, lb, note)
        self.play(SpiralIn(ga, fade_in_fraction=0.1),
                  SpiralIn(gb, fade_in_fraction=0.9), run_time=3.0)
        self.wait(1.2)
