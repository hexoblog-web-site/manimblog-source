from manim import *

CN = "STLiti"
MONO = "Consolas"


class QualityLadder(Scene):
    """五档质量：分辨率、帧率，以及同一帧静图的真实体积。"""

    def construct(self):
        title = Text("五档质量到底差在哪", font=CN, font_size=34, color=BLUE_B)
        title.to_edge(UP, buff=0.34)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        # 实测：-s 静图，同一段 1.5 秒动画
        rows = [
            ("-qk", "3840x2160", "60", "61 KB", RED_B, 3840),
            ("-qp", "2560x1440", "60", "34 KB", ORANGE, 2560),
            ("-qh", "1920x1080", "60", "23 KB", YELLOW, 1920),
            ("-qm", "1280x720", "30", "13 KB", GREEN, 1280),
            ("-ql", "854x480", "15", "8 KB", TEAL, 854),
        ]

        # 左侧：按真实比例嵌套的画幅
        cx, cy = -3.95, -0.52
        frames = VGroup()
        for _, _, _, _, col, w in rows:
            fw = 4.6 * w / 3840.0
            f = Rectangle(width=fw, height=fw * 9 / 16.0,
                          stroke_color=col, stroke_width=2,
                          fill_opacity=0)
            f.move_to(RIGHT * cx + UP * cy)
            frames.add(f)

        tag = Text("同比例画幅", font=CN, font_size=18, color=GREY_B)
        tag.next_to(frames[0], UP, buff=0.22)
        self.play(LaggedStart(*[Create(f) for f in frames], lag_ratio=0.35),
                  FadeIn(tag), run_time=1.5)

        # 右侧表头
        hx = [-0.35, 0.85, 2.95, 3.95]
        heads = ["档位", "分辨率", "帧率", "静帧体积"]
        for x, h in zip(hx, heads):
            t = Text(h, font=CN, font_size=19, color=GREY_B)
            t.move_to(UP * 2.02 + RIGHT * x, aligned_edge=LEFT)
            self.add(t)
        uline = Line(RIGHT * -0.45 + UP * 1.72, RIGHT * 5.0 + UP * 1.72,
                     color=GREY_C, stroke_width=1.2)
        self.play(Create(uline), run_time=0.4)

        y = 1.32
        for (flag, res, fps, size, col, _), frame in zip(rows, frames):
            tf = Text(flag, font=MONO, font_size=20, color=col)
            tf.move_to(UP * y + RIGHT * hx[0], aligned_edge=LEFT)
            tr = Text(res, font=MONO, font_size=18, color=WHITE)
            tr.move_to(UP * y + RIGHT * hx[1], aligned_edge=LEFT)
            tp = Text(fps, font=MONO, font_size=18, color=WHITE)
            tp.move_to(UP * y + RIGHT * hx[2], aligned_edge=LEFT)
            ts = Text(size, font=MONO, font_size=18, color=col)
            ts.move_to(UP * y + RIGHT * hx[3], aligned_edge=LEFT)
            g = VGroup(tf, tr, tp, ts)
            self.play(FadeIn(g, shift=RIGHT * 0.1),
                      Indicate(frame, color=col, scale_factor=1.04),
                      run_time=0.6)
            y -= 0.75

        note = Text("像素翻 4 倍，静帧体积约翻 7.7 倍", font=CN,
                    font_size=21, color=YELLOW)
        note.to_edge(DOWN, buff=0.3)
        self.play(FadeIn(note, shift=UP * 0.1), run_time=0.6)

        tip = Text("调参时先用 -ql 试，别一上来就 -qk", font=CN,
                   font_size=19, color=GREY_A)
        tip.next_to(note, UP, buff=0.18)
        self.play(FadeIn(tip), run_time=0.5)
        self.wait(2.4)
