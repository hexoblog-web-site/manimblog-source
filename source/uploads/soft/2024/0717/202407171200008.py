from manim import *

CN = "STLiti"
def cn(t, s=22, c=WHITE):
    return Text(t, font=CN, font_size=s, color=c)

class WaveVsWiggleDemo(Scene):
    def construct(self):
        t1 = cn("ApplyWave：波纹扩散", 36, BLUE)
        t2 = cn("Wiggle：原地抖动", 36, GREEN).shift(DOWN * 1.1)
        self.add(t1, t2)
        self.play(ApplyWave(t1, amplitude=0.3, ripples=2), run_time=1.8)
        self.play(Wiggle(t2, scale_value=1.15, rotation_angle=PI/16), run_time=1.8)
        self.play(
            ApplyWave(t1, amplitude=0.5, ripples=3),
            Wiggle(t2, scale_value=1.3, rotation_angle=PI/10),
            run_time=2,
        )
        self.wait(1.5)
