def split_file(my_input):
    lines = my_input.strip().split()
    parsed = []
    for line in lines:
        direction = line[0]  # 'L' or 'R'
        steps = int(line[1:])
        parsed.append((direction, steps))
    return counting_zeros(parsed), counting_all_zeroes(parsed)


def counting_zeros(my_input):
    pos = 50
    zeros = 0
    for direction, steps in my_input:
        if direction == 'L':
            pos = (pos - steps) % 100
        else:  # direction == 'R'
            pos = (pos + steps) % 100

        if pos == 0:
            zeros += 1
    print(zeros)
    return zeros


def counting_all_zeroes(my_input):
    pos = 50
    zeros = 0
    for direction, steps in my_input:
        if direction == 'R':
            step = 1
        else:  # 'L'
            step = -1

        for _ in range(steps):
            pos = (pos + step) % 100
            if pos == 0:
                zeros += 1
    print(zeros)
    return zeros


def open_file():
    file_path = 'resource\\advent_1st.txt'

    try:
        with open(file_path, 'r') as file:
            content = file.read()
    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")
    return split_file(content)


open_file()