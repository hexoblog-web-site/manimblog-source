# -*- coding: utf-8 -*-
"""一段 4.1 秒的讲解，四个节拍怎么排。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"
AMBER = "#ffb02e"
MINT = "#5ee0b0"
BLUE2 = "#4aa8ff"
CORAL = "#ff7a5c"
GREY = "#6f7896"
DIM = "#8a93c6"
BG = "#0d1018"

BEATS = [(0.6, CORAL, "0.6s"), (1.2, AMBER, "1.2s"),
         (0.8, BLUE2, "0.8s"), (1.5, GREY, "1.5s")]


def head(cn, en):
    t = Text(cn, font=CN, font_size=27).to_edge(UP)
    s = Text(en, font=MONO, font_size=19, color=AMBER)
    s.next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font=CN, font_size=20, color=AMBER).to_edge(DOWN)


class RhythmScore(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(head("一段 4.1 秒的讲解，四个节拍",
                      "0.6s / 1.2s / 0.8s / wait 1.5s"))

        p1 = Text("a²", font=MONO, font_size=42, color=BLUE2)
        p2 = Text("= b² + c²", font=MONO, font_size=42)
        p3 = Text("− 2bc·cosA", font=MONO, font_size=42)
        formula = VGroup(p1, p2, p3).arrange(RIGHT, buff=0.26)
        formula.move_to([0, 1.40, 0])
        note = Text("关键在最后一项：夹角 A 的余弦", font=CN, font_size=21)
        note.move_to([0, 0.40, 0])

        # 节奏条：长度按秒数分配，把它当成一张"乐谱"
        total = sum(b[0] for b in BEATS)
        left, width, y = -5.25, 10.5, -1.90
        segs, marks = [], []
        x = left
        for sec, color, label in BEATS:
            w = width * sec / total
            seg = Rectangle(width=w - 0.06, height=0.34)
            seg.set_fill(color, 0.85).set_stroke(color, 1.4)
            seg.move_to([x + w / 2, y, 0])
            segs.append(seg)
            marks.append(Text(label, font=MONO, font_size=15, color=color)
                         .move_to([x + w / 2, y + 0.38, 0]))
            x += w
        caption = Text("快 → 中 → 慢 → 停", font=CN, font_size=17, color=DIM)
        caption.move_to([0, y - 0.52, 0])
        self.add(*marks, caption)

        # 一拍：标题 0.6 秒
        self.play(FadeIn(formula[0], shift=UP * 0.3, run_time=0.6),
                  GrowFromEdge(segs[0], LEFT, run_time=0.6))
        # 二拍：剩下的项错峰写出来，合计 1.2 秒
        self.play(
            AnimationGroup(
                FadeIn(p2, shift=UP * 0.25, run_time=0.8),
                FadeIn(p3, shift=UP * 0.25, run_time=0.8),
                lag_ratio=0.5),
            GrowFromEdge(segs[1], LEFT, run_time=1.2))
        # 三拍：把关键项点一下，0.8 秒
        self.play(Indicate(p3, color=AMBER, scale_factor=1.12, run_time=0.8),
                  GrowFromEdge(segs[2], LEFT, run_time=0.8))
        # 四拍：画面不动，只留 1.5 秒给人反应
        self.play(GrowFromEdge(segs[3], LEFT, run_time=1.5))
        self.play(FadeIn(note, shift=UP * 0.2, run_time=0.5))
        self.play(FadeIn(foot("有动有停才叫节奏，一路全速等于没有节奏")),
                  run_time=0.4)
        self.wait(1.4)
