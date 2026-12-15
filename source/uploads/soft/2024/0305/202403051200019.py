from manim import *

CN = "STLiti"
MONO = "Consolas"


class SceneObjectModel(Scene):
    """Scene 对象模型：renderer/camera 实例化即有，frame 无，MultipleScene 已移除。"""

    def construct(self):
        title = VGroup(
            Text("Scene 里到底有什么", font=CN, font_size=32, color=BLUE_B),
            VGroup(Text("  0.22.1 ", font=MONO, font_size=18, color=BLUE_B),
                   Text("实测", font=CN, font_size=18, color=BLUE_B)).arrange(RIGHT, buff=0.05),
        ).arrange(RIGHT, buff=0.2).to_edge(UP, buff=0.45)
        self.play(FadeIn(title), run_time=0.6)

        box = RoundedRectangle(corner_radius=0.12, width=3.6, height=3.7, color=BLUE_B, stroke_width=2)
        box.move_to(LEFT * 3.5)
        box_lab = Text("Scene()", font=MONO, font_size=22, color=BLUE_B).move_to(box.get_center() + UP * 1.45)
        self.play(FadeIn(VGroup(box, box_lab)), run_time=0.5)

        rows = VGroup()
        for name, val, col in [("renderer", "CairoRenderer", TEAL),
                               ("camera", "Camera", BLUE),
                               ("mobjects", "[]", GREY_B),
                               ("time", "0.0", GREY_B)]:
            rows.add(VGroup(Text(name, font=MONO, font_size=16, color=col),
                            Text("=" + val, font=MONO, font_size=16, color=GREY_B)).arrange(RIGHT, buff=0.08))
        rows.arrange(DOWN, buff=0.3, aligned_edge=LEFT).next_to(box_lab, DOWN, buff=0.4)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows], lag_ratio=0.2), run_time=1.0)

        xrows = VGroup(
            VGroup(Text("frame", font=MONO, font_size=18, color=MAROON),
                   Text(" 不存在", font=CN, font_size=18, color=GREY_B)).arrange(RIGHT, buff=0.1),
            VGroup(Text("camera_frame", font=MONO, font_size=18, color=MAROON),
                   Text(" 不存在", font=CN, font_size=18, color=GREY_B)).arrange(RIGHT, buff=0.1),
            VGroup(Text("MultipleScene", font=MONO, font_size=18, color=MAROON),
                   Text(" 0.22.1 已移除", font=CN, font_size=18, color=GREY_B)).arrange(RIGHT, buff=0.1),
        ).arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to(RIGHT * 2.7)
        self.play(LaggedStart(*[FadeIn(r, shift=LEFT * 0.2) for r in xrows], lag_ratio=0.2), run_time=1.0)

        tip = Text("renderer / camera 在 __init__ 就建好；frame 由相机自己管",
                   font=CN, font_size=17, color=GREY_B).move_to(DOWN * 3.15)
        self.play(FadeIn(tip), run_time=0.5)
        self.wait(2.0)
