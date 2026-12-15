from manim import *

CN = "STLiti"
MONO = "Consolas"

# (文本, 缩进级, 颜色, 字号)
ROWS = [
    ("media/", 0, WHITE, 27),
    ("videos/", 1, GREY_A, 25),
    ("main/", 2, YELLOW, 25),
    ("1080p60/", 3, TEAL, 25),
    ("Main.mp4", 4, WHITE, 25),
    ("images/", 1, GREY_A, 25),
    ("texts/", 1, GREY_A, 25),
    ("logs/", 1, GREY_A, 25),
]


class DirTree(Scene):
    """manim 把成片塞进哪一层目录？两个占位符决定一切。"""

    def construct(self):
        title = VGroup(
            Text("media/", font=MONO, font_size=30, color=BLUE_B),
            Text(" 下面长什么样", font=CN, font_size=28, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12)
        title.to_edge(UP, buff=0.34)
        self.play(FadeIn(title), run_time=0.6)

        base_x = -4.6
        top_y = 1.85
        step = 0.62
        parent = [None, 0, 1, 2, 3, 0, 0, 0]
        xs = [base_x + r[1] * 0.62 for r in ROWS]
        ys = [top_y - i * step for i in range(len(ROWS))]

        tree = VGroup()
        for i, (txt, lvl, col, fs) in enumerate(ROWS):
            t = Text(txt, font=MONO, font_size=fs, color=col)
            t.move_to(RIGHT * xs[i] + UP * ys[i], aligned_edge=LEFT)
            tree.add(t)

        conn = VGroup()
        for i, p_ in enumerate(parent):
            if p_ is None:
                continue
            tx = xs[p_] - 0.30
            conn.add(Line(RIGHT * tx + UP * (ys[p_] - 0.22),
                          RIGHT * tx + UP * ys[i], color=GREY_D, stroke_width=2))
            conn.add(Line(RIGHT * tx + UP * ys[i],
                          RIGHT * (xs[i] - 0.12) + UP * ys[i],
                          color=GREY_D, stroke_width=2))

        self.play(LaggedStart(*[FadeIn(c) for c in conn], lag_ratio=0.05), run_time=1.0)
        for t in tree:
            self.play(FadeIn(t, shift=RIGHT * 0.12), run_time=0.18)
        self.wait(0.5)

        # 两个占位符
        main_t, q_t = tree[2], tree[3]
        b1 = SurroundingRectangle(main_t, color=YELLOW, buff=0.1, stroke_width=2)
        b2 = SurroundingRectangle(q_t, color=TEAL, buff=0.1, stroke_width=2)
        n1 = Text("脚本名", font=CN, font_size=19, color=YELLOW)
        n1.next_to(b1, RIGHT, buff=0.85)
        n2 = Text("画质档", font=CN, font_size=19, color=TEAL)
        n2.next_to(b2, RIGHT, buff=0.85)
        self.play(Create(b1), FadeIn(n1), run_time=0.5)
        self.play(Create(b2), FadeIn(n2), run_time=0.5)
        self.wait(1.0)

        tip = VGroup(
            Text("脚本名", font=CN, font_size=20, color=YELLOW),
            Text(" = 文件名去掉 .py，", font=CN, font_size=20, color=GREY_A),
            Text("画质档", font=CN, font_size=20, color=TEAL),
            Text(" = 当前 -q 档", font=CN, font_size=20, color=GREY_A),
        ).arrange(RIGHT, buff=0.06)
        tip.next_to(tree, DOWN, buff=0.4)
        self.play(FadeIn(tip), run_time=0.6)
        self.wait(2.0)
