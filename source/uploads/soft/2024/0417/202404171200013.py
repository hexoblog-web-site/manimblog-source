from manim import *

CN = "STLiti"
MONO = "Consolas"

DATA = [[1, 2], [3, 4]]


class BracketConfig(Scene):
    """括号：离多远、长多高、长什么样、染什么色。"""

    def construct(self):
        title = VGroup(
            Text("括号", font=CN, font_size=30, color=BLUE_B),
            Text("  bracket_h_buff / bracket_v_buff", font=MONO, font_size=26,
                 color=BLUE_B),
        ).arrange(RIGHT, buff=0.16)
        title.to_edge(UP, buff=0.32)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        # ---- 三个并排：默认 / 拉远 / 加高 ----
        cfgs = [
            (dict(), "默认", "h 0.25 / v 0.25", GREY_A),
            (dict(bracket_h_buff=1.0), "bracket_h_buff=1.0", "往两边让开", TEAL),
            (dict(bracket_v_buff=0.9), "bracket_v_buff=0.9", "上下长出来", YELLOW),
        ]
        grp = VGroup()
        for x, (kw, name, note, col) in zip((-4.3, 0.0, 4.3), cfgs):
            m = Matrix(DATA, h_buff=1.2, v_buff=0.8, **kw)
            m.scale(0.78).move_to(RIGHT * x + UP * 1.05)
            lab = VGroup(
                Text(name, font=(CN if name == "默认" else MONO), font_size=17,
                     color=col),
                Text(note, font=CN, font_size=16,
                     color=col),
            ).arrange(DOWN, buff=0.1)
            lab.move_to(RIGHT * x + DOWN * 0.8)
            grp.add(VGroup(m, lab))

        for g in grp:
            self.play(Create(g[0]), FadeIn(g[1], shift=UP * 0.1), run_time=0.9)
        self.wait(1.2)

        n1 = Text("bracket_v_buff 量的是「比元素区多出来的高度」，不是括号总高",
                  font=CN, font_size=19, color=YELLOW)
        n1.move_to(DOWN * 2.05)
        self.play(FadeIn(n1, shift=UP * 0.1), run_time=0.6)
        self.wait(1.6)

        # ---- 括号类型 ----
        self.play(FadeOut(grp), FadeOut(n1), run_time=0.5)
        kinds = [
            ("[", "]", "默认"),
            ("(", ")", "小括号"),
            (r"\{", r"\}", "大括号"),
            ("|", "|", "竖线"),
            ("(", "]", "左右不同"),
        ]
        base = Matrix(DATA, h_buff=1.6, v_buff=1.0)
        base.scale(1.15).move_to(UP * 0.75)
        self.play(Create(base), run_time=1.0)

        def tag(l, r, name):
            code = VGroup(
                Text("left_bracket=", font=MONO, font_size=19, color=TEAL),
                Text("'%s'" % l, font=MONO, font_size=19, color=TEAL),
                Text("right_bracket=", font=MONO, font_size=19, color=TEAL),
                Text("'%s'" % r, font=MONO, font_size=19, color=TEAL),
            ).arrange(RIGHT, buff=0.14)
            nm = Text(name, font=CN, font_size=19, color=TEAL)
            return VGroup(code, nm).arrange(RIGHT, buff=0.25)

        n2 = tag('[', ']', '默认')
        n2.next_to(base, DOWN, buff=0.55)
        self.play(FadeIn(n2, shift=UP * 0.1), run_time=0.5)

        cur = base
        for l, r, name in kinds[1:]:
            new = Matrix(DATA, h_buff=1.6, v_buff=1.0,
                         left_bracket=l, right_bracket=r)
            new.scale(1.15).move_to(UP * 0.75)
            nl = tag(l, r, name)
            nl.next_to(new, DOWN, buff=0.55)
            self.play(ReplacementTransform(cur, new), run_time=0.7)
            self.play(ReplacementTransform(n2, nl), run_time=0.3)
            cur, n2 = new, nl
            self.wait(0.55)

        # ---- 括号上色 ----
        br = cur.get_brackets()
        n3 = VGroup(
            Text("get_brackets()", font=MONO, font_size=20, color=RED),
            Text(" 拿到左右两个，可以分别染", font=CN, font_size=20, color=RED),
        ).arrange(RIGHT, buff=0.08)
        n3.next_to(cur, DOWN, buff=0.6)
        self.play(FadeOut(n2), FadeIn(n3, shift=UP * 0.1), run_time=0.5)
        self.play(br[0].animate.set_color(RED), run_time=0.5)
        self.play(br[1].animate.set_color(GREEN), run_time=0.5)
        self.wait(2.2)
