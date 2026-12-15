from manim import *

CN = "STLiti"
MONO = "Consolas"


class LabeledDotAuto(Scene):
    """radius=None 时，点的大小由 label 的对角线决定。"""

    def construct(self):
        title = Text("LabeledDot 的自动半径", font=CN, font_size=33, color=BLUE_B)
        title.to_edge(UP, buff=0.45)
        sub = Text("不传 radius 时，点会刚好包住标签", font=CN, font_size=20, color=GREY_B)
        sub.next_to(title, DOWN, buff=0.14)
        self.play(FadeIn(title, shift=DOWN * 0.2), FadeIn(sub), run_time=0.9)

        specs = [
            ("a", "单字母", 0.2604),
            ("32", "两位数字", 0.3835),
            (r"a^2", "上标", 0.4049),
            (r"\frac{1}{2}", "分式", 0.6203),
        ]
        dots = VGroup()
        for lab, _, _ in specs:
            dots.add(LabeledDot(lab, fill_color=BLUE))
        dots.arrange(RIGHT, buff=0.95).shift(UP * 0.45)

        self.play(LaggedStart(*[GrowFromCenter(d) for d in dots], lag_ratio=0.3), run_time=2.4)
        self.wait(0.5)

        caps = VGroup()
        for (lab, name, r), d in zip(specs, dots):
            cn = Text(name, font=CN, font_size=20, color=WHITE)
            rv = Text("r=%.4f" % r, font=MONO, font_size=17, color=TEAL)
            caps.add(VGroup(cn, rv).arrange(DOWN, buff=0.14).next_to(d, DOWN, buff=0.42))
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in caps], lag_ratio=0.15),
                  run_time=1.2)
        self.wait(0.6)

        formula = VGroup(
            Text("radius = buff + hypot(w, h) / 2", font=MONO, font_size=22, color=YELLOW),
            Text("buff 默认 0.1；是按对角线算，不是按较长边", font=CN, font_size=20, color=GREY_B),
        ).arrange(DOWN, buff=0.22)
        formula.to_edge(DOWN, buff=0.55)
        self.play(Write(formula[0]), FadeIn(formula[1], shift=UP * 0.1), run_time=1.3)
        self.wait(2.4)
