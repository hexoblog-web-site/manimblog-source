from manim import *


def title_block(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=19, color=YELLOW).next_to(t, DOWN, buff=0.12)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font="STLiti", font_size=21, color=YELLOW).to_edge(DOWN, buff=0.42)


def dots_of(mob, color, r=0.052):
    return VGroup(*[Dot(p, radius=r, color=color) for p in mob.points])


class PointsAlign(Scene):
    def construct(self):
        self.add(title_block("点数对不上，就配不上对", "Square: 16 points   |   Circle: 32 points"))

        sq = Square(side_length=2.2, color=RED, stroke_width=5)
        sq.move_to(LEFT * 3.45 + UP * 0.55)
        ci = Circle(radius=1.25, color=BLUE, stroke_width=5)
        ci.move_to(RIGHT * 3.45 + UP * 0.55)

        ds = dots_of(sq, YELLOW)
        dc = dots_of(ci, TEAL)

        n1 = Text("16", font="Consolas", font_size=42, color=YELLOW)
        n2 = Text("32", font="Consolas", font_size=42, color=TEAL)
        n1.move_to(LEFT * 3.45 + DOWN * 1.02)
        n2.move_to(RIGHT * 3.45 + DOWN * 1.02)
        c1 = Text("个控制点", font="STLiti", font_size=19).next_to(n1, DOWN, buff=0.10)
        c2 = Text("个控制点", font="STLiti", font_size=19).next_to(n2, DOWN, buff=0.10)

        self.play(Create(sq), Create(ci), run_time=1.2)
        self.play(
            LaggedStart(*[GrowFromCenter(d) for d in ds], lag_ratio=0.03),
            LaggedStart(*[GrowFromCenter(d) for d in dc], lag_ratio=0.02),
            FadeIn(n1), FadeIn(n2), FadeIn(c1), FadeIn(c2),
            run_time=1.2,
        )
        f1 = foot("每条边是 4 个点，圆是 8 段曲线、32 个点，数量差一倍")
        self.play(FadeIn(f1), run_time=0.4)
        self.wait(1.0)

        # Transform 内部就是这样补点的：点数少的沿原有线段插值补足
        sq.align_points(ci.copy())
        ds2 = dots_of(sq, YELLOW)
        n1b = Text("32", font="Consolas", font_size=42, color=YELLOW).move_to(n1)
        f2 = foot("补点数：方块沿自己的四条边插进新点，凑够 32 个")
        self.play(FadeOut(f1), run_time=0.2)
        self.play(FadeIn(f2), run_time=0.25)
        self.play(
            FadeOut(ds), FadeOut(n1),
            LaggedStart(*[GrowFromCenter(d) for d in ds2], lag_ratio=0.02),
            FadeIn(n1b),
            run_time=1.8,
        )
        self.wait(0.4)

        f3 = foot("只有一一对应，插值才是逐点平移，而不是整体糊掉")
        self.play(FadeOut(f2), run_time=0.2)
        self.play(FadeIn(f3), run_time=0.25)
        self.play(FadeOut(ds2), FadeOut(dc), run_time=0.4)
        self.play(Transform(sq, ci), run_time=2.4)
        self.wait(0.5)

        f4 = foot("Transform 在 begin() 里已经自动做了这件事，不必手动调")
        self.play(FadeOut(f3), run_time=0.2)
        self.play(FadeIn(f4), run_time=0.25)
        self.wait(1.4)
