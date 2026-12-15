from manim import *

CN = "STLiti"
MONO = "Consolas"


def mixed(parts, buff=0.08):
    """parts: list of (text, is_chinese, size, color) -> VGroup arranged RIGHT."""
    return VGroup(*[
        Text(s, font=(CN if zh else MONO), font_size=sz, color=col)
        for s, zh, sz, col in parts
    ]).arrange(RIGHT, buff=buff)


class FrameRateVsFps(Scene):
    """frame_rate 与 fps 的区别；-p 是 preview，不是画质档（CLI 参数实读）。"""

    def construct(self):
        title = mixed([
            ("帧率的名字：", True, 27, BLUE_B),
            ("frame_rate", False, 20, BLUE_B),
            (" vs ", True, 18, GREY_B),
            ("fps", False, 20, BLUE_B),
        ]).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        # 左：CLI 侧
        left_bg = RoundedRectangle(
            width=6.35, height=4.35, corner_radius=0.16,
            stroke_color=BLUE_B, stroke_width=1.6,
            fill_color=BLUE_B, fill_opacity=0.06,
        ).shift(LEFT * 3.35 + DOWN * 0.1)
        left_head = mixed([
            ("CLI ", False, 18, BLUE_B),
            ("侧 ", True, 18, BLUE_B),
            ("(opts ", False, 13, GREY_B),
            ("实读", True, 13, GREY_B),
            (")", False, 13, GREY_B),
        ]).move_to([-3.35, 1.82, 0])
        self.play(FadeIn(VGroup(left_bg, left_head)), run_time=0.5)

        cli_lines = [
            ([("--fps 24", False, 16, TEAL), ("  与 ", True, 13, GREY_B),
              ("--frame_rate", False, 13, GREY_B), (" 同一目标", True, 13, GREY_B)], TEAL),
            ([("--frame_rate 30", False, 16, TEAL), ("  实测同为 ", True, 13, GREY_B),
              ("30 fps", False, 13, GREY_B)], TEAL),
            ([("-p / --preview", False, 16, GOLD), ("  渲染后打开媒体，不是画质", True, 13, GREY_B)], GOLD),
            ([("-l / --live-preview", False, 16, GOLD), ("  实时预览，不是画质", True, 13, GREY_B)], GOLD),
        ]
        ly = [1.12, 0.35, -0.42, -1.19]
        for (parts, _), y in zip(cli_lines, ly):
            g = mixed(parts).move_to([-3.35, y, 0])
            self.play(FadeIn(g, shift=RIGHT * 0.2), run_time=0.35)

        # 右：Python 侧
        right_bg = RoundedRectangle(
            width=6.35, height=4.35, corner_radius=0.16,
            stroke_color=GREEN_B, stroke_width=1.6,
            fill_color=GREEN_B, fill_opacity=0.06,
        ).shift(RIGHT * 3.35 + DOWN * 0.1)
        right_head = mixed([
            ("Python ", False, 18, GREEN_B),
            ("侧 ", True, 18, GREEN_B),
            ("(config ", False, 13, GREY_B),
            ("实读", True, 13, GREY_B),
            (")", False, 13, GREY_B),
        ]).move_to([3.35, 1.82, 0])
        self.play(FadeIn(VGroup(right_bg, right_head)), run_time=0.5)

        py_lines = [
            ([("config.frame_rate", False, 16, TEAL), ("  存在，读到 ", True, 13, GREY_B),
              ("60.0", False, 13, GREY_B)], TEAL),
            ([("config.pixel_width", False, 16, TEAL), ("  读到 ", True, 13, GREY_B),
              ("1920", False, 13, GREY_B)], TEAL),
            ([("config.pixel_height", False, 16, TEAL), ("  读到 ", True, 13, GREY_B),
              ("1080", False, 13, GREY_B)], TEAL),
            ([('"fps" in config', False, 16, GOLD), ("  ", False, 13, GREY_B),
              ("False：没有 ", True, 13, GREY_B), ("fps", False, 13, GREY_B),
              (" 键", True, 13, GREY_B)], GOLD),
        ]
        for (parts, _), y in zip(py_lines, ly):
            g = mixed(parts).move_to([3.35, y, 0])
            self.play(FadeIn(g, shift=RIGHT * 0.2), run_time=0.35)

        note = mixed([
            ("结论：", True, 15, YELLOW),
            ("fps", False, 15, YELLOW),
            (" 只是命令行别名，代码里统一读 ", True, 15, YELLOW),
            ("config.frame_rate", False, 15, YELLOW),
            ("；", True, 15, YELLOW),
            ("-qp", False, 15, YELLOW),
            (" 才是 2560x1440。", True, 15, YELLOW),
        ], buff=0.06).move_to(DOWN * 3.2)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(1.1)
