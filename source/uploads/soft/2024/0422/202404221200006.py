from manim import *

CN = "STLiti"
MONO = "Consolas"


def card(title, path, col, x):
    box = RoundedRectangle(corner_radius=0.18, width=5.5, height=1.62,
                           stroke_color=col, stroke_width=2)
    box.set_fill(col, opacity=0.08).move_to(RIGHT * x + UP * 1.25)
    t1 = Text(title, font=MONO, font_size=20, color=col)
    t1.move_to(box.get_corner(UL) + RIGHT * 0.3 + DOWN * 0.42, aligned_edge=LEFT)
    t2 = Text(path, font=MONO, font_size=19, color=WHITE)
    t2.next_to(t1, DOWN, buff=0.34, aligned_edge=LEFT)
    return VGroup(box, t1, t2)


class MediaDir(Scene):
    """改 media_dir，等于把整棵树搬到别处。"""

    def construct(self):
        title = VGroup(
            Text("config.media_dir", font=MONO, font_size=30, color=BLUE_B),
            Text("：换根目录", font=CN, font_size=28, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14)
        title.to_edge(UP, buff=0.34)
        self.play(FadeIn(title), run_time=0.6)

        left = card('config.media_dir = "media"', "media/videos/main/1080p60/",
                    GREY_A, -3.45)
        right = card('config.media_dir = "D:/build"', "D:/build/videos/main/1080p60/",
                     TEAL, 3.45)
        left[0].set_fill(GREY_D, opacity=0.3)
        self.play(FadeIn(left), run_time=0.7)
        self.play(FadeIn(right, shift=RIGHT * 0.2), run_time=0.7)

        arrow = Arrow(LEFT * 0.75 + UP * 1.25, RIGHT * 0.75 + UP * 1.25,
                      color=YELLOW, stroke_width=5, buff=0)
        self.play(GrowArrow(arrow), run_time=0.5)
        self.wait(1.4)

        # 模板
        tip = VGroup(
            Text("{media_dir}", font=MONO, font_size=20, color=YELLOW),
            Text("/videos/", font=MONO, font_size=20, color=GREY_A),
            Text("{module_name}", font=MONO, font_size=20, color=YELLOW),
            Text("/", font=MONO, font_size=20, color=GREY_A),
            Text("{quality}", font=MONO, font_size=20, color=TEAL),
        ).arrange(RIGHT, buff=0.02)
        tip.move_to(DOWN * 0.45)
        cap = Text("video_dir 本身就是一个模板串，三段都是占位符", font=CN,
                   font_size=20, color=GREY_A)
        cap.next_to(tip, DOWN, buff=0.4)
        self.play(FadeIn(tip), run_time=0.6)
        self.play(FadeIn(cap), run_time=0.5)
        self.wait(1.4)

        # 跟着走的不止视频
        more = VGroup(
            Text("images_dir   ", font=MONO, font_size=19, color=BLUE_C),
            Text("log_dir   ", font=MONO, font_size=19, color=BLUE_C),
            Text("text_dir   ", font=MONO, font_size=19, color=BLUE_C),
            Text("partial_movie_dir", font=MONO, font_size=19, color=BLUE_C),
        ).arrange(RIGHT, buff=0.12)
        more2 = Text("全都挂在 media_dir 下面，一起搬走", font=CN, font_size=19, color=GREY_A)
        more2.next_to(more, DOWN, buff=0.22)
        grp = VGroup(more, more2).move_to(DOWN * 2.55)
        self.play(FadeIn(grp), run_time=0.6)
        self.wait(2.0)
