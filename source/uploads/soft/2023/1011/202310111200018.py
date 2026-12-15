from manim import *

CN = "STLiti"
MONO = "Consolas"


class ListColor(Scene):
    """列表配色：BulletedList 逐项 set_color + 中文列表 Text 配色。"""

    def construct(self):
        title = VGroup(
            Text("列表配色：", font=CN, font_size=28, color=BLUE_B),
            Text("set_color", font=MONO, font_size=22, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        # 公式列表：逐项取色（submobject 是 MathTexPart，set_color 实测生效）
        bl = BulletedList(
            r"$a^2+b^2=c^2$", r"$E=mc^2$", r"$e^{i\pi}+1=0$",
            font_size=28, buff=0.6,
        ).move_to(UP * 1.35)
        for item, col in zip(bl.submobjects, [RED_B, TEAL, GOLD]):
            item.set_color(col)
        self.play(Write(bl), run_time=1.2)

        blcap = VGroup(
            Text("公式项逐行着色：", font=CN, font_size=15, color=BLUE_B),
            Text("set_color", font=MONO, font_size=15, color=BLUE_B),
        ).arrange(RIGHT, buff=0.05).next_to(bl, UP, buff=0.5)
        self.play(FadeIn(blcap), run_time=0.5)

        # 中文列表：Text 配色同样逐项设置
        zh = VGroup(
            Text("· 红色条目", font=CN, font_size=22, color=RED_B),
            Text("· 青色条目", font=CN, font_size=22, color=TEAL),
            Text("· 金色条目", font=CN, font_size=22, color=GOLD),
        ).arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to(DOWN * 1.55)
        self.play(FadeIn(zh, shift=UP * 0.2), run_time=1.0)

        note = VGroup(
            Text("实测：", font=CN, font_size=14, color=YELLOW),
            Text("BulletedList", font=MONO, font_size=14, color=YELLOW),
            Text(" 的每行是一个 ", font=CN, font_size=14, color=YELLOW),
            Text("MathTexPart", font=MONO, font_size=14, color=YELLOW),
            Text("，可直接 ", font=CN, font_size=14, color=YELLOW),
            Text("set_color", font=MONO, font_size=14, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 3.25)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.0)
