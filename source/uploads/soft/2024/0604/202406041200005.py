from manim import *

CN = "STLiti"
MONO = "Consolas"


class CoreObjectsOverview(Scene):
    """三者协同总览：Scene 播放 Animation，Animation 改变 Mobject。"""

    def construct(self):
        title = Text("Scene / Mobject / Animation", font=MONO, font_size=38, color=BLUE_B)
        title.to_edge(UP, buff=0.42)
        sub = Text("一次动画里的三个角色", font=CN, font_size=24, color=GREY_B)
        sub.next_to(title, DOWN, buff=0.12)

        self.play(FadeIn(title, shift=DOWN * 0.2), FadeIn(sub), run_time=0.9)

        specs = [
            ("Scene", "舞台：容器与时间", BLUE),
            ("Mobject", "演员：可见对象", GREEN),
            ("Animation", "剧本：怎么变", ORANGE),
        ]
        cards = VGroup()
        for name, desc, col in specs:
            frame = RoundedRectangle(
                corner_radius=0.18, width=3.4, height=1.5,
                stroke_color=col, stroke_width=3,
                fill_color=col, fill_opacity=0.07,
            )
            n = Text(name, font=MONO, font_size=30, color=col)
            d = Text(desc, font=CN, font_size=20, color=GREY_B)
            n.move_to(frame.get_center() + UP * 0.3)
            d.move_to(frame.get_center() + DOWN * 0.32)
            cards.add(VGroup(frame, n, d))
        cards.arrange(RIGHT, buff=0.42).move_to(UP * 1.42)

        for c in cards:
            self.play(FadeIn(c, shift=UP * 0.15), run_time=0.45)
        self.wait(0.4)

        sq = Square(side_length=1.45, color=RED, fill_opacity=0.28)
        sq.move_to(DOWN * 0.58)
        self.play(Create(sq), run_time=1.0)
        self.play(Indicate(cards[1][0], color=GREEN, scale_factor=1.04), run_time=0.7)
        self.wait(0.3)

        self.play(sq.animate.shift(RIGHT * 2.2), run_time=1.1)
        self.play(Indicate(cards[2][0], color=ORANGE, scale_factor=1.04), run_time=0.7)
        self.play(sq.animate.shift(LEFT * 2.2), run_time=1.0)

        self.play(Indicate(cards[0][0], color=BLUE, scale_factor=1.04), run_time=0.7)

        tag = Text("场景里的一个对象", font=CN, font_size=20, color=GREY_B)
        tag.next_to(sq, DOWN, buff=0.26)
        self.play(FadeIn(tag, shift=UP * 0.1), run_time=0.5)

        code = Text("Scene.play(Animation(Mobject))", font=MONO, font_size=26, color=WHITE)
        code.next_to(tag, DOWN, buff=0.42)
        self.play(Write(code), run_time=1.2)
        self.wait(2.2)
