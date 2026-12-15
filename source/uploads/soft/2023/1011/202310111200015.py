from manim import *

CN = "STLiti"
MONO = "Consolas"


class ChineseList(Scene):
    """中文列表：BulletedList 传中文触发 Unicode 错，改用 Text(STLiti) + VGroup 自搭。"""

    def construct(self):
        title = VGroup(
            Text("中文列表：", font=CN, font_size=28, color=BLUE_B),
            Text("Text + VGroup", font=MONO, font_size=21, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        # 中文列表：每行一个 Text，自己加圆点，左对齐
        items = VGroup(
            Text("· 勾股定理", font=CN, font_size=26, color=TEAL),
            Text("· 质能方程", font=CN, font_size=26, color=TEAL),
            Text("· 欧拉公式", font=CN, font_size=26, color=TEAL),
        ).arrange(DOWN, buff=0.24, aligned_edge=LEFT).move_to(UP * 1.3)
        self.play(Write(items), run_time=1.2)

        # 模拟 fade_all_but：把其余行降到半透明，突出第 1 行
        self.play(
            items[1].animate.set_opacity(0.3),
            items[2].animate.set_opacity(0.3),
            run_time=0.6,
        )
        self.play(
            items[1].animate.set_opacity(1),
            items[2].animate.set_opacity(1),
            items[0].animate.set_opacity(0.3),
            run_time=0.6,
        )
        self.play(items[0].animate.set_opacity(1), run_time=0.4)

        # 中英同句：中文说明 + 代码名，各用各的字体
        mix = VGroup(
            Text("中文列表用 ", font=CN, font_size=19, color=GOLD),
            Text("Text", font=MONO, font_size=19, color=GOLD),
            Text(" 自搭，", font=CN, font_size=19, color=GOLD),
            Text("BulletedList", font=MONO, font_size=19, color=GOLD),
            Text(" 只吃英文", font=CN, font_size=19, color=GOLD),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 1.9)
        self.play(FadeIn(mix), run_time=0.7)

        note = VGroup(
            Text("实测：", font=CN, font_size=14, color=YELLOW),
            Text("BulletedList", font=MONO, font_size=14, color=YELLOW),
            Text(" 传中文抛 Unicode 错；中文项用 ", font=CN, font_size=14, color=YELLOW),
            Text("STLiti", font=MONO, font_size=14, color=YELLOW),
            Text(" 字体自己排", font=CN, font_size=14, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 3.25)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.0)
