import os

def get_content(file_name):
    f = open(file_name)
    content = f.read().splitlines()
    new_content = []
    for line in content:
        new_line = []
        for element in line:
            new_line.append(element)
        new_content.append(new_line)
    f.close()
    return new_content


def part_1(content):

    counter = 0
    no_rows = len(content)
    no_cols = len(content[0])

    for row in range(no_rows):
        for col in range(no_cols):

            if content[row][col] == ".":
                continue

            for col_cont in range(col + 1, no_cols):
                if content[row][col_cont] == "#" :
                    for row_cont in range(row + 1, no_rows):
                        if content[row_cont][col_cont] == "#" and content[row_cont][col] == "#":
                            if abs(row_cont - row) == abs(col_cont - col):
                                counter += 1




    return counter


def part_2(content):

    counter = 0
    no_rows = len(content)
    no_cols = len(content[0])

    list_positions = []
    for row in range(no_rows):
        for col in range(no_cols):

            if content[row][col] == "#":
                list_positions.append((row, col))

    while len(list_positions) >= 4:
        pos = 0
        position_1 = list_positions[pos]

        for pos_cont in range(1, len(list_positions)):
            position_2 = list_positions[pos_cont]

            distance = ((position_2[0] - position_1[0]), (position_2[1]- position_1[1]))
            distance_backwards = (distance[1], -distance[0])

            position_3 = ((position_1[0] + distance_backwards[0]), (position_1[1] + distance_backwards[1]))
            position_4 = ((position_2[0] + distance_backwards[0]), (position_2[1] + distance_backwards[1]))

            #print(position_1, position_2, position_3, position_4)

            if position_3 in list_positions and position_4 in list_positions:
                #print("distance", distance, "distance_back", distance_backwards)
                #print("found:", position_1, position_2, position_3, position_4)

                counter += 1

        list_positions.remove(position_1)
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
