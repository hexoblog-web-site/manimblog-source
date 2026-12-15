# -*- coding: utf-8 -*-
"""四种形状匹配合用：一行一框标对应关系，叉出待查项，划线给结论。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 20, color), cn(text, 18, color)).arrange(
        DOWN, buff=0.10).to_edge(DOWN, buff=0.30)


class AnnotateCorrespondence(Scene):
    def construct(self):
        title = cn("标注对应关系：四种对象各司其职", 28)
        title.to_edge(UP, buff=0.32)
        self.play(FadeIn(title), run_time=0.6)

        cir = Circle(radius=0.5, color=RED, stroke_width=6)
        cir.move_to([-3.9, 2.0, 0])
        sqr = Square(side_length=0.85, color=GREEN, stroke_width=6)
        sqr.move_to([-3.9, 0.2, 0])
        tri = Triangle(color=BLUE, stroke_width=6).scale(0.55)
        tri.move_to([-3.9, -1.6, 0])
        names = VGroup(
            cn("圆形", 34).move_to([2.3, 2.0, 0]),
            cn("正方形", 34).move_to([2.3, 0.2, 0]),
            cn("三角形", 34).move_to([2.3, -1.6, 0]))
        shapes = VGroup(cir, sqr, tri)
        self.play(FadeIn(shapes), FadeIn(names), run_time=1.0)
        c0 = cap("VGroup(shape, name)",
                 "左边图形、右边名称，先摆成两列")
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.4)
        self.play(FadeOut(c0), run_time=0.3)

        boxes = VGroup()
        for i, col in enumerate((RED, GREEN, BLUE)):
            row = VGroup(shapes[i], names[i])
            boxes.add(SurroundingRectangle(row, color=col, buff=0.18))
        for b in boxes:
            self.play(Create(b), run_time=0.9)
        c1 = cap("SurroundingRectangle(row, buff=0.18)",
                 "一行一框，颜色和图形对上，对应关系立刻清楚", TEAL)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c1), run_time=0.3)

        cross = Cross(sqr, stroke_color=YELLOW, stroke_width=8,
                      scale_factor=1.1)
        self.play(Create(cross), run_time=0.9)
        c2 = cap("Cross(sqr, stroke_color=YELLOW)",
                 "有疑问的那一项先打叉，叉要打在图形上", YELLOW)
        self.play(FadeIn(c2), run_time=0.5)
        self.wait(1.7)
        self.play(FadeOut(c2), run_time=0.3)

        ul = Underline(names[2], color=ORANGE, buff=0.16, stroke_width=6)
        self.play(Create(ul), run_time=0.8)
        c3 = cap("Underline(names[2], color=ORANGE)",
                 "核对无误的结论再划线强调，别一上来就满屏标", ORANGE)
        self.play(FadeIn(c3), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c3), run_time=0.3)
        c4 = cap("BackgroundRectangle / Cross / SurroundingRectangle / Underline",
                 "垫底、打叉、框选、划线，四种标注各管一件事", GREY_B)
        self.play(FadeIn(c4), run_time=0.5)
        self.wait(1.9)
