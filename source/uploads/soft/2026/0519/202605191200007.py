from manim import *

class TypewriterTitle(Scene):
    def construct(self):
        cursor = Line(DOWN * 0.1, RIGHT * 0.2 + DOWN * 0.1, color=YELLOW)
        title1 = Text("Welcome to My Channel", font_size=30)
        title2 = Text("Let's Learn Manim!", font_size=30, color=BLUE)
        self.play(TypeWithCursor(title1, cursor, keep_cursor_y=True, time_per_char=0.06))
        self.play(Blink(cursor, blinks=3), run_time=0.5)
        self.play(UntypeWithCursor(title1, cursor, keep_cursor_y=True, time_per_char=0.04, leave_cursor_on=True))
        self.play(Blink(cursor, blinks=3), run_time=0.5)
        self.play(TypeWithCursor(title2, cursor, buff=0.2, time_per_char=0.07))
        self.play(Blink(cursor), run_time=0.5)
        self.wait(0.6)
