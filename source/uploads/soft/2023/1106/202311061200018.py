from manim import *

CN = "STLiti"
MONO = "Consolas"


class ParaMixed(Scene):
    """中英混排长段落：Paragraph 只有一个 font，混排必须拆成 VGroup(Text(CN), Text(EN)).arrange(RIGHT)。"""

    def construct(self):
        title = VGroup(
            Text("中英混排长段落", font=CN, font_size=31, color=BLUE_B),
            Text("  VGroup + arrange(RIGHT)", font=MONO, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.36)
        self.play(FadeIn(title, shift=DOWN * 0.12), run_time=0.6)

        def mixed_line(chunks, size=25):
            parts = []
            for txt, is_cn in chunks:
                parts.append(Text(txt, font=CN if is_cn else MONO,
                                  font_size=size,
                                  color=WHITE if is_cn else YELLOW))
            return VGroup(*parts).arrange(RIGHT, buff=0.06)

        lines = VGroup(
            mixed_line([("在 ", True), ("Manim CE 0.22.1", False),
                        (" 中，", True), ("Paragraph", False), (" 专门管长文本。", True)]),
            mixed_line([("中文交给 ", True), ("STLiti", False),
                        ("，代码交给 ", True), ("Consolas", False), ("。", True)]),
            mixed_line([("同一句混排要拆成 ", True), ("VGroup(...).arrange(RIGHT)", False),
                        ("，否则中文会变白方块。", True)], size=23),
        ).arrange(DOWN, buff=0.55, aligned_edge=LEFT).move_to(UP * 0.55)
        self.play(LaggedStart(*[FadeIn(ln, shift=UP * 0.1) for ln in lines],
                              lag_ratio=0.2), run_time=1.2)

        why = VGroup(
            Text("原因：", font=CN, font_size=16, color=GRAY_B),
            Text("Paragraph", font=MONO, font_size=16, color=TEAL),
            Text(" 只有一个 ", font=CN, font_size=16, color=GRAY_B),
            Text("font", font=MONO, font_size=16, color=TEAL),
            Text("；", font=CN, font_size=16, color=GRAY_B),
            Text("Consolas", font=MONO, font_size=16, color=YELLOW),
            Text(" 写中文会出白方块", font=CN, font_size=16, color=GRAY_B),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 1.55)
        self.play(FadeIn(why), run_time=0.6)

        tip = VGroup(
            Text("写法：", font=CN, font_size=15, color=GRAY_B),
            Text('VGroup(Text("', font=MONO, font_size=13, color=YELLOW),
            Text("中文", font=CN, font_size=13, color=YELLOW),
            Text('", font="STLiti"), Text("EN", font="Consolas")).arrange(RIGHT)',
                 font=MONO, font_size=13, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).to_edge(DOWN, buff=0.38)
        self.play(FadeIn(tip), run_time=0.5)
        self.wait(2.2)
