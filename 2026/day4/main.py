import os
from itertools import combinations, product

def get_content(file_name):
    f = open(file_name)
    content = f.read().splitlines()
    new_content = []
    f.close()
    return content

check_string = "roygbv"
def part_1(content):

    counter = 0

    for line in content:
        found_combi = False
        chars_to_check = []
        for char in check_string:
            exists = line.count(char)
            if exists == 0:
                continue
            else:
                chars_to_check.append(char)

        #print("chars: ", chars_to_check)

        if len(chars_to_check) == 0:
            counter += 1
            continue

        for amount in range(len(chars_to_check), len(line) + 1):
            if found_combi:
                break
            combinations = list(product(chars_to_check, repeat=amount))
            for combi in combinations:
                # print("combi: ", combi)
                amount_copy = int(len(line) / len(combi)) + 1
                check_combi = ''.join(combi) * amount_copy
                found = True
                for i in range(len(line)):
                    if line[i] == '?':
                        continue
                    if line[i] != check_combi[i]:
                        found = False
                        break
                if found:
                    counter += amount
                    # print("found: ", check_combi, "in", line, "with", amount)
                    found_combi = True
                    break
    return counter


def part_2(content):

    counter = 0
    long_string = ""
    for line in content:
        long_string += line

    chars_to_check = []

    for char in check_string:
        chars_to_check.append(char)

    print("chars: ", chars_to_check)
    checked_combis = []

    for amount in range(1, len(long_string) + 1):
        print(amount)

        combinations = list(product(chars_to_check, repeat=amount))

        for combi in combinations:
            combi = ''.join(combi)

            for checked_combi in checked_combis:
                diff = int(len(combi) / len(checked_combi))
                mult_checked_combi = checked_combi * diff

                if mult_checked_combi == combi:
                    break

            checked_combis.append(combi)
            # print("combi: ", combi)
            amount_copy = int(len(long_string) / len(combi)) + 1
            check_combi = combi * amount_copy
            found = True
            for i in range(len(long_string)):
                if long_string[i] == '?':
                    continue
                if long_string[i] != check_combi[i]:
                    found = False
                    break
            if found:
                counter += amount
                print("found: ", check_combi, "in", long_string, "with", amount)
                return 8888888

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
