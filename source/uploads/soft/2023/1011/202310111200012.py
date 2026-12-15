from manim import *

CN = "STLiti"
MONO = "Consolas"


class OrderedListDemo(Scene):
    """有序列表：0.22.1 无 OrderedList 类，用 MathTex + VGroup 手工编号。"""

    def construct(self):
        title = VGroup(
            Text("有序列表：", font=CN, font_size=28, color=BLUE_B),
            Text("MathTex + VGroup", font=MONO, font_size=21, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        # 左侧：BulletedList 圆点列表
        bl = BulletedList("first", "second", "third", font_size=26, buff=0.5)
        bl.move_to(UP * 0.4 + LEFT * 3.6)
        blcap = VGroup(
            Text("圆点：", font=CN, font_size=14, color=TEAL),
            Text("BulletedList", font=MONO, font_size=14, color=TEAL),
        ).arrange(RIGHT, buff=0.04).next_to(bl, UP, buff=0.55)

        # 右侧：MathTex 数学环境里写 \mathbf{n.} 做手工编号
        ol = VGroup(
            MathTex(r"\mathbf{1.}\;\text{first}", font_size=24),
            MathTex(r"\mathbf{2.}\;\text{second}", font_size=24),
            MathTex(r"\mathbf{3.}\;\text{third}", font_size=24),
        ).arrange(DOWN, buff=0.32, aligned_edge=LEFT)
        ol.move_to(UP * 0.4 + RIGHT * 3.4)
        olcap = VGroup(
            Text("编号：", font=CN, font_size=14, color=GOLD),
            Text("MathTex", font=MONO, font_size=14, color=GOLD),
        ).arrange(RIGHT, buff=0.04).next_to(ol, UP, buff=0.55)

        self.play(FadeIn(blcap), FadeIn(olcap), run_time=0.5)
        self.play(Write(bl), Write(ol), run_time=1.4)

        note = VGroup(
            Text("实测：", font=CN, font_size=14, color=YELLOW),
            Text("OrderedList", font=MONO, font_size=14, color=YELLOW),
            Text(" 在 0.22.1 不存在；", font=CN, font_size=14, color=YELLOW),
            Text("MathTex", font=MONO, font_size=14, color=YELLOW),
            Text(" 数学环境可写 ", font=CN, font_size=14, color=YELLOW),
            Text(r"\mathbf{n.}", font=MONO, font_size=14, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 3.25)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.0)
