from manim import *

CN = "STLiti"
MONO = "Consolas"


class OutputName(Scene):
    """文件名默认取 Scene 类名，-o 换名字，-s 出的 PNG 还带版本号。"""

    def construct(self):
        title = VGroup(
            Text("-o", font=MONO, font_size=30, color=BLUE_B),
            Text(" 与 ", font=CN, font_size=28, color=BLUE_B),
            Text("-s", font=MONO, font_size=30, color=BLUE_B),
            Text("：改的是文件名", font=CN, font_size=28, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12)
        title.to_edge(UP, buff=0.34)
        self.play(FadeIn(title), run_time=0.6)

        cmd = Text("manim -ql demo.py Main", font=MONO, font_size=21, color=GREY_A)
        cmd.move_to(UP * 2.0)
        self.play(FadeIn(cmd), run_time=0.5)

        folder = Text("videos/main/1080p60/", font=MONO, font_size=21, color=BLUE_C)
        folder.move_to(UP * 1.0)
        self.play(FadeIn(folder), run_time=0.5)

        chip = RoundedRectangle(corner_radius=0.12, width=2.5, height=0.62,
                                stroke_color=WHITE, stroke_width=2)
        chip.set_fill(WHITE, opacity=0.06).next_to(folder, DOWN, buff=0.35)
        name = Text("Main.mp4", font=MONO, font_size=22, color=WHITE)
        name.move_to(chip)
        self.play(FadeIn(chip), FadeIn(name), run_time=0.5)

        note = Text("不传 -o，就用 Scene 的类名", font=CN, font_size=20, color=GREY_A)
        note.next_to(chip, RIGHT, buff=0.6)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(1.3)

        # ---- -o 改名 ----
        cmd2 = Text("manim -ql demo.py Main -o my_demo", font=MONO, font_size=21, color=GREY_A)
        cmd2.move_to(UP * 2.0)
        name2 = Text("my_demo.mp4", font=MONO, font_size=22, color=YELLOW)
        name2.move_to(chip)
        note2 = VGroup(
            Text("-o", font=MONO, font_size=20, color=YELLOW),
            Text(" 换名字，后缀不用写", font=CN, font_size=20, color=GREY_A),
        ).arrange(RIGHT, buff=0.08)
        note2.next_to(chip, RIGHT, buff=0.6)
        self.play(FadeTransform(cmd, cmd2), run_time=0.4)
        self.play(FadeTransform(note, note2), run_time=0.3)
        self.play(FadeTransform(name, name2), run_time=0.6)
        self.wait(1.4)

        # ---- -s 出的 PNG ----
        folder2 = Text("images/main/", font=MONO, font_size=21, color=PURPLE)
        folder2.move_to(DOWN * 1.35)
        self.play(FadeIn(folder2, shift=DOWN * 0.15), run_time=0.5)

        chip2 = RoundedRectangle(corner_radius=0.12, width=5.2, height=0.62,
                                 stroke_color=PURPLE, stroke_width=2)
        chip2.set_fill(PURPLE, opacity=0.12).next_to(folder2, DOWN, buff=0.3)
        png = Text("Demo_ManimCE_v0.22.1.png", font=MONO, font_size=21, color=WHITE)
        png.move_to(chip2)
        s_tag = VGroup(
            Text("-s", font=MONO, font_size=20, color=PURPLE),
            Text(" 只存最后一帧，名字自动带引擎版本", font=CN, font_size=20, color=GREY_A),
        ).arrange(RIGHT, buff=0.08)
        s_tag.next_to(chip2, DOWN, buff=0.28)
        self.play(FadeIn(chip2), FadeIn(png), run_time=0.5)
        self.play(FadeIn(s_tag), run_time=0.5)
        self.wait(2.0)
