import os
from itertools import combinations, product, permutations
import sys
import matplotlib.pyplot as plt

def get_content(file_name):
    f = open(file_name)
    content = f.read().split()
    f.close()
    return content

def part_1(content):
    start = 0
    results = []
    combi_plus_result = {}
    combinations = []
    for i in range(4):
        perm = product(content, repeat=i)
        for combi in perm:

            combinations.append(list(combi))

    for combi in combinations:
        result = 0
        for button in combi:
            button = button.replace("[", "").replace("]", "")
            if "*" in button:
                num = int(button.replace("*", ""))
                result = result * num
            elif "/" in button:
                num = int(button.replace("/", ""))
                result = int(result / num)

            elif "->" in button:
                num1 = button.split("->")[0]
                num2 = button.split("->")[1]
                result = int(str(result).replace(str(num1), str(num2)))
            elif "oct" in button:
                oct_num = oct(result)
                result = int(oct_num[2:])
            elif "bksp" in button:
                if result < 10:
                    result = 0
                else:
                    result = int(str(result)[:-1])
            else:
                num = int(button)
                if result == 0:
                    result = num
                else:
                    result = result * 10 + num
        if result not in results:
            results.append(result)
        combi_plus_result[result] = combi


    return sum(results)

def part_2(content):

    counter = 0

    return counter


def main():
    content = get_content("input_test.txt")
    test_1 = part_1(content)
    test_2 = part_2(content)

    content = get_content("input.txt")
    res_1 = part_1(content)
    res_2 = part_2(content)

    print("RESULT TEST 1:", test_1)
    print("RESULT 1:", res_1)
    print("RESULT TEST 2:", test_2)
    print("RESULT 2:", res_2)


if __name__ == '__main__':
    main()

