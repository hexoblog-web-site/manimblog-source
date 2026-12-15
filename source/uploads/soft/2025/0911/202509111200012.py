from manim import *


def title_block(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=19, color=YELLOW).next_to(t, DOWN, buff=0.12)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font="STLiti", font_size=21, color=YELLOW).to_edge(DOWN, buff=0.42)


class ChainMorph(Scene):
    def construct(self):
        self.add(title_block("同一个对象，可以一路变下去", "Transform(m, t1) -> (m, t2) -> (m, t3)"))

        m = Square(side_length=2.2, color=RED, stroke_width=6).set_fill(RED, opacity=0.55)
        m.move_to(UP * 0.25)

        step = Text("1 / 3", font="Consolas", font_size=22, color=GREY_B)
        step.to_corner(UL, buff=0.55)

        targets = [
            Circle(radius=1.15, color=BLUE, stroke_width=6).set_fill(BLUE, opacity=0.55),
            Triangle(radius=1.45, color=GREEN,
                     stroke_width=6).set_fill(GREEN, opacity=0.55),
            Star(outer_radius=1.32, inner_radius=0.53, color=GOLD,
                 stroke_width=6).set_fill(GOLD, opacity=0.55),
        ]

        self.play(Create(m), FadeIn(step), run_time=1.0)
        f1 = foot("起点是一个方块，记作 m")
        self.play(FadeIn(f1), run_time=0.4)
        self.wait(0.6)

        f2 = foot("每一次 Transform 都只是给 m 换一个新目标")
        self.play(FadeOut(f1), run_time=0.2)
        self.play(FadeIn(f2), run_time=0.25)
        for i, t in enumerate(targets):
            self.play(Transform(m, t.move_to(UP * 0.25)), run_time=2.0)
            if i < 2:
                new_step = Text(f"{i + 2} / 3", font="Consolas", font_size=22, color=GREY_B)
                new_step.to_corner(UL, buff=0.55)
                self.play(Transform(step, new_step), run_time=0.3)
        self.wait(0.5)

        f3 = foot("全程只有 m 一个对象，没有新建、也没有替换")
        self.play(FadeOut(f2), run_time=0.2)
        self.play(FadeIn(f3), run_time=0.25)
        self.wait(1.5)
