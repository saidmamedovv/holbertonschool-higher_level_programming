#!/usr/bin/python3
from calculator_1 import add, sub, mull, div
a = 10
b = 5
if __name__ == "__main__":
    print(a, '+', b, '=', '{}'.format(add(a, b)))
    print(a, '-', b, '=', '{}'.format(sub(a, b)))
    print(a, '*', b, '=', '{}'.format(mull(a, b)))
    print(a, '/', b, '=', '{}'.format(div(a, b)))
