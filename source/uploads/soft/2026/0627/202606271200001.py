# -*- coding: utf-8 -*-
# 辅助函数 1：已知两点，用 SymPy 求直线方程 y = kx + b 的 k 和 b
# 运行：python 20260627120000901.py

from sympy import Symbol, solve


def get_line(p1, p2):
    """已知两点 p1(x1,y1)、p2(x2,y2)，求直线 y=kx+b 的 k 和 b"""
    k = Symbol("k")
    b = Symbol("b")
    expr1 = p1[0] * k + b - p1[1]
    expr2 = p2[0] * k + b - p2[1]
    ret = solve((expr1, expr2), dict=True)
    return {"k": ret[0][k], "b": ret[0][b]}


if __name__ == "__main__":
    print("过 (0,1) 与 (2,3) 的直线：", get_line((0, 1), (2, 3)))
