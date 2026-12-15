from manim import *

CN = "STLiti"
MONO = "Consolas"

TRAPS = [
    ("config.media_dir = ...", "写在 construct() 里",
     "目录在渲染器启动时就定了，改完没有任何效果",
     "写在模块顶部，import 的时候生效"),
    ("--media_dir", "对上脚本里那一行",
     "脚本在参数解析之后才 import，那一行会把它改回去",
     "要么走命令行，要么走脚本，别两边都设"),
    ('"../media"', "相对路径",
     "相对的是运行 manim 时的当前目录，不是脚本所在目录",
     "想稳就写绝对路径，或从 __file__ 拼"),
]


class PathTraps(Scene):
    """三个坑：改晚了、被覆盖、相对谁。"""

    def construct(self):
        title = VGroup(
            Text("config.media_dir", font=MONO, font_size=30, color=BLUE_B),
            Text(" 的三个坑", font=CN, font_size=28, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14)
        title.to_edge(UP, buff=0.34)
        self.play(FadeIn(title), run_time=0.6)

        y = 1.5
        for code, label, why, good in TRAPS:
            box = RoundedRectangle(corner_radius=0.16, width=11.8, height=1.5,
                                   stroke_color=GREY_D, stroke_width=2)
            box.set_fill(GREY_E, opacity=0.45).move_to(UP * y)

            l1 = VGroup(
                Text("×", font=MONO, font_size=24, color=RED),
                Text(code, font=MONO, font_size=20, color=RED_A),
                Text(" " + label, font=CN, font_size=19, color=WHITE),
            ).arrange(RIGHT, buff=0.16)
            l1.move_to(box.get_corner(UL) + RIGHT * 0.38 + DOWN * 0.34,
                       aligned_edge=LEFT)
            l2 = Text(why, font=CN, font_size=17, color=GREY_A)
            l2.next_to(l1, DOWN, buff=0.14, aligned_edge=LEFT)
            l3 = VGroup(
                Text("√", font=MONO, font_size=19, color=GREEN),
                Text(good, font=CN, font_size=17, color=GREEN_A),
            ).arrange(RIGHT, buff=0.16)
            l3.next_to(l2, DOWN, buff=0.1, aligned_edge=LEFT)

            self.play(FadeIn(box), run_time=0.3)
            self.play(FadeIn(l1), run_time=0.3)
            self.play(FadeIn(l2, shift=DOWN * 0.08), run_time=0.28)
            self.play(FadeIn(l3, shift=DOWN * 0.08), run_time=0.28)
            self.wait(0.7)
            y -= 1.62

        n1 = VGroup(
            Text("实测：脚本顶部写 ", font=CN, font_size=18, color=GREY_A),
            Text("config.media_dir", font=MONO, font_size=18, color=YELLOW),
            Text(" 时，命令行 ", font=CN, font_size=18, color=GREY_A),
            Text("--media_dir", font=MONO, font_size=18, color=YELLOW),
            Text(" 就白传了", font=CN, font_size=18, color=GREY_A),
        ).arrange(RIGHT, buff=0.04)
        n2 = Text("那条命令指的那个目录，一个文件都不会生成", font=CN, font_size=17,
                  color=GREY_B)
        note = VGroup(n1, n2).arrange(DOWN, buff=0.16).move_to(DOWN * 3.35)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(3.0)
