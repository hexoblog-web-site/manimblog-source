from manim import *
import numpy as np

def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)
def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)
def bg_image(h=60, w=100, mode=0):
    a = np.zeros((h, w, 4), dtype=np.uint8)
    a[:, :, 3] = 255
    if mode == 0:
        a[:, :, 0] = np.linspace(10, 90, w, dtype=np.uint8)[None, :]
        a[:, :, 2] = np.linspace(60, 160, w, dtype=np.uint8)[None, :]
    elif mode == 1:
        a[:, :, 1] = np.linspace(20, 110, h, dtype=np.uint8)[:, None]
        a[:, :, 2] = np.linspace(40, 130, h, dtype=np.uint8)[:, None]
    else:
        a[:, :, 0] = 120
        a[:, :, 1] = 70
        a[:, :, 2] = np.linspace(30, 140, w, dtype=np.uint8)[None, :]
    return ImageMobject(a)

class BgMatte(Scene):
    def construct(self):
        bg = bg_image(mode=2).scale_to_fit_width(config.frame_width).scale_to_fit_height(config.frame_height)
        self.add(bg)
        self.add(head("背景图：给文字加局部底板", "SurroundingRectangle / set_fill"))
        txt = Text("局部底板让公式更清晰", font="STLiti", font_size=38, color=WHITE)
        plate = SurroundingRectangle(txt, color=BLACK, buff=0.22).set_fill(BLACK, opacity=0.75).set_stroke(opacity=0)
        grp = VGroup(plate, txt)
        self.play(FadeIn(grp), run_time=1.4)
        self.play(grp.animate.shift(UP * 0.7), run_time=1.2)
        formula = MathTex(r"a^2+b^2=c^2", color=YELLOW).scale(1.4).next_to(grp, DOWN, buff=0.7)
        plate2 = SurroundingRectangle(formula, color=BLACK, buff=0.2).set_fill(BLACK, opacity=0.75).set_stroke(opacity=0)
        self.play(FadeIn(VGroup(plate2, formula)), run_time=1.2)
        self.play(FadeIn(foot("底板只覆盖文字周围，比全屏遮罩更精准")), run_time=0.4)
        self.wait(1.4)
