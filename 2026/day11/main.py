import os
from itertools import combinations, product
import sys
import matplotlib.pyplot as plt

def get_content(file_name):
    f = open(file_name)
    content = f.read().splitlines()
    f.close()
    return content


def work_through(content, start):

    acc = start

    for line in content:
        res, compact_line = line.split(" = ")
        if "if" in line:
            formula, clause = compact_line.split("if")
            first, comparator, second = clause.strip().split(" ")

            if comparator == ">":
                assert first == "acc"
                if acc <= int(second):
                    continue
            if comparator == "<":
                assert first == "acc"
                if acc >= int(second):
                    continue

        else:
            formula = compact_line

        first, operator, second = formula.strip().split(" ")

        if operator == "+":
            if first == "acc":
                acc = acc + int(second)
            elif second == "acc":
                acc = int(first) + acc
        elif operator == "-":
            if first == "acc":
                acc = acc - int(second)
            elif second == "acc":
                acc = int(first) - acc

    return acc

year = 2026

def part_1(content):
    counter = 0

    acc = work_through(content, year)
    return acc

def part_2(content):

    counter = 0
    accs = []
    n_points = 100
    start, stop = -sys.maxsize - 1, sys.maxsize
    step = (stop - start) // n_points  # 184467440737095 on 64-bit

    x_values = list(range(start, stop, step))
    last_x_values = []
    current_closest = 0

    while counter <100:
        print("new round")
        for i in x_values:

            acc = work_through(content, i)

            accs.append(acc)
            if acc == year:
                counter += 1


        closest = min(accs, key=lambda x: abs(x - year))
        print("closest: ", closest)
        print("cclosest: ", current_closest)

            # if closest changes, we can't lose the indices. but what to do

        index = accs.index(closest)
        closest_x_value = x_values[index]

        if current_closest == 0 or current_closest == closest:
            current_closest = closest
            start, stop = x_values[index - 1], x_values[index + 1]

        else:
            print("closest changed")
            n_points *= 2
            start, stop = x_values[0], x_values[-1]
            current_closest = closest



        print(start, x_values[index], stop)
        step = (stop - start) // int(n_points)

        last_x_values = x_values.copy()
        x_values = list(range(start, stop, step))
        x_values.append(closest_x_value)
        x_values.sort()
        accs = []

    last_check = list(range(last_x_values[0], last_x_values[-1]))
    accs = []
    counter = 0
    for i in last_check:
        acc = work_through(content, i)
        accs.append(acc)
        if acc == year:
            counter += 1

    print(counter)
    return counter


def main():
    content = get_content("input_test.txt")
    test_1 = part_1(content)
    print("RESULT TEST 1:", test_1)
    # test_2 = part_2(content)

    content = get_content("input.txt")
    # res_1 = part_1(content)
    res_2 = part_2(content)
#
    #
    # print("RESULT 1:", res_1)
    # print("RESULT TEST 2:", test_2)
    # print("RESULT 2:", res_2)


if __name__ == '__main__':
    main()
