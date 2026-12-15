from manim import *

CN = "STLiti"
MONO = "Consolas"


class TitleAnimation(Scene):
    """标题动画进场：Title 是普通 Mobject，FadeIn/Write/GrowFromCenter 都能用。0.22.1 实测。"""

    def construct(self):
        header = VGroup(
            Text("标题动画：", font=CN, font_size=28, color=BLUE_B),
            Text("进场", font=MONO, font_size=22, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.35)
        self.play(FadeIn(header), run_time=0.5)

        # FadeIn：整体淡入（标签放正下方，避免被长下划线挤出画面）
        t1 = Title("FadeIn", font_size=30).move_to(UP * 2.6)
        self.play(FadeIn(t1), run_time=0.7)
        lab1 = VGroup(
            Text("FadeIn", font=MONO, font_size=15, color=TEAL),
            Text("：整体淡入", font=CN, font_size=15, color=TEAL),
        ).arrange(RIGHT, buff=0.08).move_to(UP * 2.0)
        self.play(FadeIn(lab1), run_time=0.5)

        # Write：逐笔写出
        t2 = Title("Write", font_size=30).move_to(UP * 1.2)
        self.play(Write(t2), run_time=0.9)
        lab2 = VGroup(
            Text("Write", font=MONO, font_size=15, color=TEAL),
            Text("：逐笔写出", font=CN, font_size=15, color=TEAL),
        ).arrange(RIGHT, buff=0.08).move_to(UP * 0.6)
        self.play(FadeIn(lab2), run_time=0.5)

        # GrowFromCenter：从中心放大
        t3 = Title("Grow", font_size=30).move_to(DOWN * 0.2)
        self.play(GrowFromCenter(t3), run_time=0.8)
        lab3 = VGroup(
            Text("GrowFromCenter", font=MONO, font_size=15, color=GOLD),
            Text("：中心放大", font=CN, font_size=15, color=GOLD),
        ).arrange(RIGHT, buff=0.08).move_to(DOWN * 0.8)
        self.play(FadeIn(lab3), run_time=0.5)

        # 中文标题自搭：文字 Write + 下划线 Create 分开进场
        zh = Text("标题动画进场", font=CN, font_size=32, color=BLUE_B).move_to(DOWN * 1.8)
        ul = Line(LEFT, RIGHT, color=BLUE_B, stroke_width=3).set_width(zh.width).next_to(zh, DOWN, buff=0.12)
        self.play(Write(zh), run_time=0.9)
        self.play(Create(ul), run_time=0.5)
        lab4 = VGroup(
            Text("Text + Line", font=MONO, font_size=15, color=GOLD),
            Text("：中文自搭，文字与下划线分开进场", font=CN, font_size=14, color=GOLD),
        ).arrange(RIGHT, buff=0.08).move_to(DOWN * 2.6)
        self.play(FadeIn(lab4), run_time=0.5)

        note = VGroup(
            Text("实测：", font=CN, font_size=14, color=YELLOW),
            Text("Title", font=MONO, font_size=14, color=YELLOW),
            Text(" 是普通 ", font=CN, font_size=14, color=YELLOW),
            Text("Mobject", font=MONO, font_size=14, color=YELLOW),
            Text("，", font=CN, font_size=14, color=YELLOW),
            Text("FadeIn / Write / GrowFromCenter", font=MONO, font_size=14, color=YELLOW),
            Text(" 都能用；下划线随整体进场", font=CN, font_size=14, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 3.5)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(1.0)
