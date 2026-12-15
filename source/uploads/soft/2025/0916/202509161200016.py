from manim import *


def title_block(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=19, color=YELLOW).next_to(t, DOWN, buff=0.12)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font="STLiti", font_size=21, color=YELLOW).to_edge(DOWN, buff=0.42)


class AlphaDriven(Scene):
    def construct(self):
        self.add(title_block("参数推着形状走", "UpdateFromAlphaFunc + interpolate_color"))

        home = LEFT * 2.7 + DOWN * 0.25
        sq = Square(side_length=1.0, color=BLUE, stroke_width=8)
        sq.set_fill(BLUE, opacity=0.55).move_to(home)

        tv = ValueTracker(1.0)

        readout = always_redraw(
            lambda: VGroup(
                Text("边长", font="STLiti", font_size=28, color=GREY_A),
                Text(f"{tv.get_value():.2f}", font="Consolas", font_size=46, color=ORANGE),
            )
            .arrange(RIGHT, buff=0.22)
            .move_to(RIGHT * 3.5 + DOWN * 0.1)
        )

        hint = Text("蓝 → 橙，同一个 alpha 说了算", font="STLiti", font_size=20, color=GREY_B)
        hint.next_to(readout, DOWN, buff=0.55)

        def upd(mob, alpha):
            side = 1.0 + 1.6 * alpha
            col = interpolate_color(BLUE, ORANGE, alpha)
            new = Square(side_length=side, color=col, stroke_width=8)
            new.set_fill(col, opacity=0.55).move_to(home)
            mob.become(new)
            tv.set_value(side)

        self.play(Create(sq), FadeIn(readout), FadeIn(hint), run_time=0.9)
        self.wait(0.3)

        self.play(UpdateFromAlphaFunc(sq, upd, run_time=4.0))
        self.play(
            FadeIn(foot("alpha 从 0 到 1：边长 1.00 → 2.60，颜色蓝 → 橙")),
            run_time=0.5,
        )
        self.wait(1.5)
