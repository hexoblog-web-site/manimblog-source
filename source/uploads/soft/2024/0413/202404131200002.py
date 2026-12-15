from manim import *

CN = "STLiti"
MONO = "Consolas"


class ThreeWays(Scene):
    """三个入口，改的其实是同一件事：相机每帧铺什么底色。"""

    def construct(self):
        title = VGroup(
            Text("背景色", font=CN, font_size=30, color=BLUE_B),
            Text(" 三个入口", font=CN, font_size=30, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12)
        title.to_edge(UP, buff=0.35)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        specs = [
            ("config", "config.background_color", "模块顶部，全局生效", BLUE),
            ("camera", "self.camera.background_color", "场景里，随时可改", TEAL),
            ("file", "manim.cfg  [CLI]", "项目默认，跟着仓库走", PURPLE),
        ]
        cards = VGroup()
        for key, code, note, col in specs:
            box = RoundedRectangle(corner_radius=0.18, width=4.05, height=1.7,
                                   stroke_color=col, stroke_width=2,
                                   fill_color=col, fill_opacity=0.08)
            c1 = Text(code, font=MONO, font_size=15, color=col)
            c2 = Text(note, font=CN, font_size=16, color=GREY_A)
            grp = VGroup(c1, c2).arrange(DOWN, buff=0.22).move_to(box.get_center())
            cards.add(VGroup(box, grp))
        cards.arrange(RIGHT, buff=0.3).move_to(UP * 1.15)

        for c in cards:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=0.6)
        self.wait(0.6)

        note = VGroup(
            Text("三个入口改的是同一件事：", font=CN, font_size=21, color=GREY_A),
            Text("相机每帧铺什么底色", font=CN, font_size=21, color=YELLOW),
        ).arrange(RIGHT, buff=0.06)
        note.move_to(DOWN * 0.15)
        self.play(FadeIn(note, shift=UP * 0.1), run_time=0.6)

        mech = VGroup(
            Text("Scene 启动时", font=CN, font_size=19, color=GREY_A),
            Text("  camera.background_color = config.background_color", font=MONO,
                 font_size=18, color=TEAL),
        ).arrange(RIGHT, buff=0.05)
        mech.move_to(DOWN * 0.95)
        self.play(FadeIn(mech, shift=UP * 0.1), run_time=0.6)

        tip = Text("所以相机那份是副本：改 config 不会回头改相机", font=CN,
                   font_size=19, color=RED)
        tip.move_to(DOWN * 1.75)
        self.play(FadeIn(tip, shift=UP * 0.1), run_time=0.6)
        self.wait(2.4)
