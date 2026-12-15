from manim import *


def title_block(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=19, color=YELLOW).next_to(t, DOWN, buff=0.12)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font="STLiti", font_size=21, color=YELLOW).to_edge(DOWN, buff=0.42)


class SquareToCircle(Scene):
    def construct(self):
        self.add(title_block("一个对象，点对点变成另一个", "Transform(mobject, target)"))

        sq = Square(side_length=2.9, color=RED, stroke_width=6).set_fill(RED, opacity=0.55)
        sq.move_to(UP * 0.10)
        ci = Circle(radius=1.62, color=BLUE, stroke_width=6).set_fill(BLUE, opacity=0.55)
        ci.move_to(UP * 0.10)

        self.play(Create(sq), run_time=1.0)
        f1 = foot("先摆一个红色的正方形")
        self.play(FadeIn(f1), run_time=0.4)
        self.wait(0.7)

        f2 = foot("Transform 把它插值成蓝色圆：形状和颜色一起走")
        self.play(FadeOut(f1), run_time=0.2)
        self.play(FadeIn(f2), run_time=0.25)
        self.play(Transform(sq, ci), run_time=2.8)
        self.wait(0.5)

        f3 = foot("动画结束后，场景里站着的仍然是 sq 这个对象")
        self.play(FadeOut(f2), run_time=0.2)
        self.play(FadeIn(f3), run_time=0.25)
        self.wait(1.5)
