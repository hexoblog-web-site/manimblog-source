# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> SpringOscillator

from manim import *
import sympy as sp
import numpy as np

class SpringOscillator(Scene):
    def construct(self):
        # ========== SymPy 符号求解微分方程 ==========
        t_sym = sp.Symbol("t", real=True)
        m_sym, k_sym = sp.symbols("m k", positive=True)
        # 弹簧振子方程：m·x'' + k·x = 0  →  通解 x(t) = A·cos(ωt) + B·sin(ωt)
        A, B = sp.symbols("A B")
        omega = sp.sqrt(k_sym / m_sym)
        x_expr = A * sp.cos(omega * t_sym) + B * sp.sin(omega * t_sym)
        # 手动代入初始条件：x(0)=2, x'(0)=0
        eq1 = sp.Eq(x_expr.subs(t_sym, 0), 2)              # A = 2
        eq2 = sp.Eq(sp.diff(x_expr, t_sym).subs(t_sym, 0), 0)  # ω·B = 0
        sol_const = sp.solve([eq1, eq2], [A, B])
        # 代入参数：m=1, k=4 → ω=2 → x(t) = 2cos(2t)
        x_final = x_expr.subs(sol_const).subs({m_sym: 1, k_sym: 4})
        x_func = sp.lambdify(t_sym, x_final, "numpy")  # 编译为 NumPy 函数

        # ========== Manim 场景搭建 ==========
        number_line = NumberLine(x_range=[-3, 3, 1], length=8).shift(DOWN * 1.5)
        self.play(Create(number_line))

        fixed_point = number_line.number_to_point(-3) + UP * 0.8
        ball = Circle(radius=0.2, color=RED, fill_opacity=0.8)
        ball.move_to(number_line.number_to_point(x_func(0)) + UP * 0.8)

        # ========== 弹簧：固定端 -3，总圈数恒定 → 压缩时圈挤紧、拉伸时圈拉开 ==========
        total_turns = 16      # 总圈数固定（u 走 0→1 恒为 16 个周期），压缩感来自圈距变化
        amp = 0.08            # 螺旋振幅
        spring = always_redraw(lambda: ParametricFunction(
            lambda u: [
                fixed_point[0] + u * (ball.get_center()[0] - 0.2 - fixed_point[0]),
                fixed_point[1] + amp * np.sin(TAU * total_turns * u),
                0,
            ],
            t_range=[0, 1, 0.001],
            color=WHITE,
            stroke_width=2.5,
        ))

        self.play(DrawBorderThenFill(ball), Create(spring))

        # ========== ValueTracker 驱动动画（核心机制）==========
        time_tracker = ValueTracker(0)  # 虚拟时钟
        # 更新器：每帧用 SymPy 解析解计算精确位置
        ball.add_updater(lambda m: m.set_x(
            number_line.number_to_point(
                x_func(time_tracker.get_value())  # x(t) 精确值！
            )[0]
        ))

        # 播放：虚拟时间从 0 流逝到 5 秒
        self.play(
            time_tracker.animate.set_value(5),
            run_time=5,
            rate_func=linear,
        )
        self.wait(1)
