from manim import *

CN = "STLiti"
MONO = "Consolas"


class CameraSwitch(Scene):
    """相机那份是副本：construct 里改 config 不会回头改相机。"""

    def badge(self, lines, edge_color):
        box = RoundedRectangle(corner_radius=0.16, width=6.7, height=0.95,
                               stroke_color=edge_color, stroke_width=2,
                               fill_color=WHITE, fill_opacity=0.88)
        body = VGroup(*[
            Text(ln, font=MONO if ln.startswith(("self.", "config", "camera")) else CN,
                 font_size=18, color=BLACK)
            for ln in lines
        ]).arrange(DOWN, buff=0.1)
        body.move_to(box.get_center())
        return VGroup(box, body)

    def construct(self):
        title = Text("construct 里改：谁真的生效？", font=CN, font_size=30,
                     color=YELLOW)
        title.to_edge(UP, buff=0.35)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        demo = VGroup(
            Text("白字 / 白线", font=CN, font_size=27, color=WHITE),
            Line(LEFT * 2.0, RIGHT * 2.0, color=WHITE, stroke_width=5),
        ).arrange(DOWN, buff=0.35)
        demo.move_to(UP * 1.15)
        self.play(FadeIn(demo), run_time=0.6)

        b1 = self.badge([
            "self.camera.background_color = \"#F2F2F2\"",
            "立刻生效",
        ], TEAL)
        b1.move_to(DOWN * 0.55)
        self.play(FadeIn(b1, shift=UP * 0.12), run_time=0.6)

        self.camera.background_color = "#F2F2F2"
        self.wait(0.4)
        b2 = self.badge([
            "camera = #F2F2F2",
            "画面真的变了：白字白线消失",
        ], BLUE)
        b2.move_to(DOWN * 0.55)
        self.play(ReplacementTransform(b1, b2), run_time=0.6)
        self.wait(0.8)

        b3 = self.badge([
            "config.background_color = RED",
            "相机没跟着改，画面还是浅灰",
        ], RED)
        b3.move_to(DOWN * 0.55)
        config.background_color = RED
        self.play(ReplacementTransform(b2, b3), run_time=0.6)
        self.wait(1.0)

        self.camera.background_color = "#0B1E3A"
        b4 = self.badge([
            "self.camera.background_color = \"#0B1E3A\"",
            "只有直接改相机，才会再换一次",
        ], TEAL)
        b4.move_to(DOWN * 0.55)
        self.play(ReplacementTransform(b3, b4), run_time=0.6)
        self.wait(0.8)

        note = Text("config 是模板，相机是已经照着模板建好的对象", font=CN,
                    font_size=18, color=YELLOW)
        note.move_to(DOWN * 2.0)
        self.play(FadeIn(note, shift=UP * 0.1), run_time=0.5)
        self.wait(2.2)
