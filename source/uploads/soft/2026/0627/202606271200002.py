# -*- coding: utf-8 -*-
# 辅助函数 2：已知两条直线方程，用 SymPy 求交点坐标
# 运行：python 20260627120000902.py

import numpy as np
from sympy import Symbol, solve


def cross_points(l1, l2):
    """已知两条直线方程 {'k':..,'b':..}，求交点坐标"""
    x = Symbol("x")
    y = Symbol("y")
    expr1 = l1["k"] * x + l1["b"] - y
    expr2 = l2["k"] * x + l2["b"] - y
    ret = solve((expr1, expr2), dict=True)
    return np.array((float(ret[0][x]), float(ret[0][y]), 0))


if __name__ == "__main__":
    print("y=x+1 与 y=-x+4 的交点：",
          cross_points({"k": 1, "b": 1}, {"k": -1, "b": 4}))
