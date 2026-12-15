from manim import *

CN = "STLiti"
MONO = "Consolas"

# (-q 档, 宽, 高, 帧率)
LEVELS = [
    ("l", 854, 480, 15),
    ("m", 1280, 720, 30),
    ("h", 1920, 1080, 60),
    ("p", 2560, 1440, 60),
    ("k", 3840, 2160, 60),
]
K = 2.6 / 3840.0


class QualityRow(Scene):
    """五档画质，目录名就是档位；默认档是 h。"""

    def construct(self):
        title = VGroup(
            Text("-q", font=MONO, font_size=30, color=BLUE_B),
            Text(" 五档：目录名跟着档位走", font=CN, font_size=28, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14)
        title.to_edge(UP, buff=0.34)
        self.play(FadeIn(title), run_time=0.6)

        base_y = -0.55
        widths = [w * K for _, w, h, _ in LEVELS]
        gap = 0.26
        total = sum(widths) + gap * (len(LEVELS) - 1)
        x = -total / 2

        blocks = VGroup()
        labels = VGroup()
        for i, (tag, w, h, fps) in enumerate(LEVELS):
            bw, bh = w * K, h * K
            col = ORANGE if tag == "h" else BLUE_C
            r = Rectangle(width=bw, height=bh, stroke_color=col, stroke_width=2.4)
            r.set_fill(col, opacity=0.12)
            r.move_to(RIGHT * (x + bw / 2) + UP * (base_y + bh / 2))

            t1 = Text("-%s" % tag, font=MONO, font_size=20, color=col)
            t2 = Text("%dx%d" % (w, h), font=MONO, font_size=14, color=GREY_A)
            t3 = Text("%d fps" % fps, font=MONO, font_size=14, color=GREY_A)
            lab = VGroup(t1, t2, t3).arrange(DOWN, buff=0.08)
            lab.move_to(RIGHT * (x + bw / 2) + UP * (base_y - 0.5), aligned_edge=UP)

            blocks.add(r)
            labels.add(lab)
            x += bw + gap

        baseline = Line(LEFT * (total / 2 + 0.3) + UP * base_y,
                        RIGHT * (total / 2 + 0.3) + UP * base_y,
                        color=GREY_D, stroke_width=2)
        self.play(Create(baseline), run_time=0.4)
        for i in range(len(LEVELS)):
            self.play(GrowFromEdge(blocks[i], DOWN), FadeIn(labels[i]), run_time=0.35)
        self.wait(0.8)

        # 默认档
        idx = 2
        star = blocks[idx]
        arrow = Arrow(star.get_top() + UP * 1.35, star.get_top() + UP * 0.12,
                      color=ORANGE, stroke_width=4, buff=0.05)
        tag = VGroup(
            Text("默认", font=CN, font_size=20, color=ORANGE),
            Text(" high_quality", font=MONO, font_size=18, color=ORANGE),
            Text(" = 1080p60", font=MONO, font_size=18, color=ORANGE),
        ).arrange(RIGHT, buff=0.14)
        tag.next_to(arrow, UP, buff=0.12)
        self.play(GrowArrow(arrow), FadeIn(tag), run_time=0.6)
        self.wait(1.2)

        tip = VGroup(
            Text("目录名不是「高清」这种词，是 ", font=CN, font_size=19, color=GREY_A),
            Text("1080p60", font=MONO, font_size=19, color=TEAL),
            Text(" 这种「高 x 帧率」拼出来的", font=CN, font_size=19, color=GREY_A),
        ).arrange(RIGHT, buff=0.05)
        tip.move_to(DOWN * 3.0)
        self.play(FadeIn(tip), run_time=0.6)
        self.wait(2.0)
