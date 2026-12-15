from manim import *


def title_block(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=19, color=YELLOW).next_to(t, DOWN, buff=0.12)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font="STLiti", font_size=21, color=YELLOW).to_edge(DOWN, buff=0.42)


class TransformVsReplacement(Scene):
    def construct(self):
        self.add(title_block("变形结束后，屏幕上剩下谁", "Transform   vs   ReplacementTransform"))

        L = LEFT * 3.05 + UP * 0.80
        R = RIGHT * 3.05 + UP * 0.80

        la = Square(side_length=1.55, color=RED, stroke_width=5).set_fill(RED, 0.55)
        lb = Circle(radius=0.92, color=BLUE, stroke_width=5).set_fill(BLUE, 0.55)
        ra = Square(side_length=1.55, color=RED, stroke_width=5).set_fill(RED, 0.55)
        rb = Circle(radius=0.92, color=BLUE, stroke_width=5).set_fill(BLUE, 0.55)
        for m, pos in ((la, L), (lb, L), (ra, R), (rb, R)):
            m.move_to(pos)

        tL = Text("Transform", font="Consolas", font_size=24, color=YELLOW)
        tR = Text("Replacement", font="Consolas", font_size=24, color=YELLOW)
        tR2 = Text("Transform", font="Consolas", font_size=24, color=YELLOW)
        tL.move_to(L + DOWN * 1.15)
        tR.move_to(R + DOWN * 1.02)
        tR2.move_to(R + DOWN * 1.44)
        div = Line(UP * 2.2, DOWN * 2.4, color=GREY, stroke_width=1.2, stroke_opacity=0.5)

        self.play(
            Create(la), Create(ra),
            FadeIn(tL), FadeIn(tR), FadeIn(tR2), FadeIn(div),
            run_time=1.1,
        )
        f1 = foot("两边都是红方块变蓝圆，看上去一模一样")
        self.play(FadeIn(f1), run_time=0.4)
        self.play(
            Transform(la, lb),
            ReplacementTransform(ra, rb),
            run_time=2.4,
        )
        self.wait(0.4)

        s1 = Text("la in scene: True", font="Consolas", font_size=19, color=GREEN)
        s2 = Text("ra in scene: False", font="Consolas", font_size=19, color=ORANGE)
        s1.next_to(tL, DOWN, buff=0.24)
        s2.next_to(tR2, DOWN, buff=0.24)

        f2 = foot("但场景里留下的对象，已经不是同一个了")
        self.play(FadeOut(f1), run_time=0.2)
        self.play(FadeIn(f2), FadeIn(s1), FadeIn(s2), run_time=0.25)
        self.wait(1.2)

        f3 = foot("对 la 变色：屏幕上的圆直接变金")
        self.play(FadeOut(f2), run_time=0.2)
        self.play(FadeIn(f3), run_time=0.25)
        self.play(la.animate.set_color(GOLD), run_time=1.1)
        self.wait(0.3)

        s2b = Text("ra in scene: True", font="Consolas", font_size=19, color=ORANGE)
        s2b.next_to(tR2, DOWN, buff=0.24)
        ra_tag = Text("ra", font="Consolas", font_size=22, color=ORANGE)
        ra_tag.move_to(RIGHT * 5.55 + DOWN * 0.42)

        ra_anim = ra.animate.move_to(RIGHT * 5.55 + UP * 0.80).set_color(GOLD)
        ra_anim.set_fill(GOLD, opacity=0.80)

        f4 = foot("对 ra 变色：它从内存里冒出来，跑到旁边")
        self.play(FadeOut(f3), run_time=0.2)
        self.play(FadeIn(f4), run_time=0.25)
        self.play(
            ra_anim,
            FadeOut(s2), FadeIn(s2b), FadeIn(ra_tag),
            run_time=1.3,
        )
        self.wait(0.4)

        f5 = foot("它没被销毁，只是不在场景里；右边该动的是 rb")
        self.play(FadeOut(f4), run_time=0.2)
        self.play(FadeIn(f5), run_time=0.25)
        self.wait(1.5)
