from manim import *


def title_block(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=19, color=YELLOW).next_to(t, DOWN, buff=0.12)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font="STLiti", font_size=21, color=YELLOW).to_edge(DOWN, buff=0.42)


class GroupMorph(Scene):
    def construct(self):
        self.add(title_block("整组一起变，按顺序一一对应", "Transform(vgroup_a, vgroup_b)"))

        colors = [RED, GREEN, BLUE]
        R = 0.64

        def ball(c, pos):
            ball = Circle(radius=R, color=c, stroke_width=5).set_fill(c, opacity=0.55)
            return ball.move_to(pos)

        row = VGroup(*[
            ball(c, LEFT * 2.55 + RIGHT * 2.55 * i + DOWN * 1.95)
            for i, c in enumerate(colors)
        ])
        tri = VGroup(
            ball(RED, UP * 1.18),
            ball(GREEN, LEFT * 2.15 + DOWN * 0.62),
            ball(BLUE, RIGHT * 2.15 + DOWN * 0.62),
        )

        self.play(Create(row), run_time=1.1)
        f1 = foot("三个球，红绿蓝，排成一行")
        self.play(FadeIn(f1), run_time=0.4)
        self.wait(0.6)

        f2 = foot("整组变形：一排变成三角形，每个球各走各的")
        self.play(FadeOut(f1), run_time=0.2)
        self.play(FadeIn(f2), run_time=0.25)
        self.play(Transform(row, tri), run_time=2.6)
        self.wait(0.5)

        f3 = foot("配对依据是子对象索引：第 1 个对第 1 个，第 2 个对第 2 个")
        self.play(FadeOut(f2), run_time=0.2)
        self.play(FadeIn(f3), run_time=0.25)
        self.wait(1.6)

        f4 = foot("顺序一乱，颜色就会交叉飞过去，中间撞成一团")
        self.play(FadeOut(f3), run_time=0.2)
        self.play(FadeIn(f4), run_time=0.25)
        self.wait(1.4)
