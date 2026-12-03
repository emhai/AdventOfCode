import os

def get_content(file_name):
    f = open(file_name)
    content = f.read()
    f.close()
    return content

check_string = "roygbv"

def part_1(content):

    current_char = "r"
    counter = 0
    for i in content:
        distance = check_string.find(i) - check_string.find(current_char)
        if distance == 0:
            distance = 6
        if distance < 0:
            distance += 6

        current_char = i
        counter += distance

    return counter



def part_2(content):
    map = {    }
    check_string_compact = ""

    for element in check_string:
        if not element in content:
            continue
        map[element] = content.count(element)
        check_string_compact += element

    if check_string_compact[0] == "r":
        check_string_compact = check_string_compact[1:]
        check_string_compact = check_string_compact + "r"

    print(check_string_compact)
    check_string_compact = check_string_compact[::-1]
    final_string = ""

    for char in check_string_compact:
        final_string += char * map[char]

    distance = part_1(final_string)
    return distance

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
