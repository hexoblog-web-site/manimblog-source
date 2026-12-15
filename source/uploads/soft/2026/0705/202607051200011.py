from manim import *

CN = "STLiti"
MONO = "Consolas"


class GroupRelativeAndIndex(Scene):
    """组内相对位置：group[1] 单动 vs 整组 shift；VGroup 可索引、切片、嵌套。"""

    def construct(self):
        header = VGroup(
            Text("组内相对位置：", font=CN, font_size=27, color=PURPLE),
            Text("group[1] / group.shift", font=MONO, font_size=20, color=PURPLE),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.4)
        self.play(FadeIn(header), run_time=0.5)

        row = VGroup(
            Circle(radius=0.5, color=BLUE),
            Square(side_length=0.95, color=YELLOW),
            Triangle(color=RED).scale(0.55),
            Dot(color=TEAL, radius=0.16),
        ).arrange(RIGHT, buff=0.8)
        self.play(FadeIn(row), run_time=0.6)

        tip1 = VGroup(
            Text("只动 ", font=CN, font_size=16, color=GOLD),
            Text("group[1]", font=MONO, font_size=16, color=GOLD),
            Text("：单个成员上移", font=CN, font_size=16, color=GOLD),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 2.4)
        self.play(row[1].animate.shift(UP * 1.3), run_time=0.8)
        self.play(FadeIn(tip1), run_time=0.3)

        tip2 = VGroup(
            Text("整组 ", font=CN, font_size=16, color=GOLD),
            Text("group.shift", font=MONO, font_size=16, color=GOLD),
            Text("：全员一起下移", font=CN, font_size=16, color=GOLD),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 3.0)
        self.play(row.animate.shift(DOWN * 1.3), run_time=0.8)
        self.play(FadeIn(tip2), run_time=0.3)

        nested = VGroup(VGroup(Dot(LEFT * 0.2), Dot(RIGHT * 0.2)), row)
        self.play(nested.animate.arrange(DOWN, buff=0.7), run_time=0.8)
        cap = VGroup(
            Text("嵌套 VGroup：组里还能装组，", font=CN, font_size=16, color=GREY_B),
            Text("len(group)=4", font=MONO, font_size=16, color=GREY_B),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 3.5)
        self.play(FadeIn(cap), run_time=0.3)
        self.wait(1.0)
