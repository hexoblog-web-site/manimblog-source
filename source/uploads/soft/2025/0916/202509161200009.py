from manim import *


def title_block(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=19, color=YELLOW).next_to(t, DOWN, buff=0.12)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font="STLiti", font_size=21, color=YELLOW).to_edge(DOWN, buff=0.42)


class MatchingCompare(Scene):
    def construct(self):
        self.add(
            title_block(
                "文字变长，两种变形方式",
                "top: Transform   |   bottom: TransformMatchingShapes",
            )
        )

        FS = 88
        top_a = Text("图像", font="STLiti", font_size=FS, color=YELLOW).move_to(UP * 1.55)
        top_b = Text("图像的变形", font="STLiti", font_size=FS, color=YELLOW).move_to(UP * 1.55)
        bot_a = Text("图像", font="STLiti", font_size=FS, color=TEAL).move_to(DOWN * 1.55)
        bot_b = Text("图像的变形", font="STLiti", font_size=FS, color=TEAL).move_to(DOWN * 1.55)

        self.play(FadeIn(top_a), FadeIn(bot_a), run_time=0.8)
        self.wait(0.4)

        self.play(
            Transform(top_a, top_b, run_time=2.8),
            TransformMatchingShapes(bot_a, bot_b, run_time=2.8),
        )
        self.play(
            FadeIn(foot("上面把两个字硬拉成五个，下面保留原字、新的字补进来")),
            run_time=0.5,
        )
        self.wait(1.5)
