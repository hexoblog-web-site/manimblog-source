from manim import *

CN = "STLiti"
def cn(t, s=22, c=WHITE):
    return Text(t, font=CN, font_size=s, color=c)

class TitleWaveDemo(Scene):
    def construct(self):
        title = cn("波纹入场：ApplyWave", 44, YELLOW)
        self.add(title)
        self.play(ApplyWave(title, amplitude=0.28, ripples=2), run_time=2)
        self.wait(0.5)
