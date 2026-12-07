

waypoints = ['r', 'o', 'y', 'g', 'b', 'v']




waypoint_matrix = {
    'r': [6, 1, 2, 3, 4, 5],
    'o': [5, 6, 1, 2, 3, 4],
    'y': [4, 5, 6, 1, 2, 3],
    'g': [3, 4, 5, 6, 1, 2],
    'b': [2, 3, 4, 5, 6, 1],
    'v': [1, 2, 3, 4, 5, 6]
    }

def read_waypoint_data(waypoint_file_path: str):
    with open(waypoint_file_path, "r") as f:
        return [s.lower() for s in f.read() if s.isalpha()]


def travel(input: str):
    program = list(input)

    print(program)

    movement = 0

    program_waypoint_index = 0
    next_waypoint = program[program_waypoint_index]

    i = 0

    while program_waypoint_index < len(program):

        found = False

        while found is False:
            waypoint = waypoints[(i+1)%len(waypoints)]
            if next_waypoint == waypoint:
                movement += 1
                #program_waypoint_index += 1
                if program_waypoint_index > len(program)-1:
                    break

                program_waypoint_index += 1

                if program_waypoint_index < len(program):
                    next_waypoint = program[program_waypoint_index]
                found = True

            else:
                movement += 1

            i += 1

        #i += 1

    return movement


def weight_input(input: str, sliced_list: list) -> dict:
    weights = waypoint_matrix[input]

    weighted_inputs = []

    for input in sliced_list:
        idx = waypoints.index(input)
        weighted_inputs.append({input: weights[idx]})

    sorted_list = []
    highest_value = -1
    for item in weighted_inputs:
        print(item)

    return weighted_inputs


def rearrange_input_for_max_distance(input_data):
    # rybryb -> rrbbyy
    rearranged_input = []

    for i, input in enumerate(input_data):
        weighted_inputs = weight_input(input, input_data[slice(i, len(input_data))])

    return rearranged_input;


def main():
    input = read_waypoint_data("day2/inputdata.txt")
    #input = "obbvb"
    input_data = [s.lower() for s in input]

    rearranged_input = rearrange_input_for_max_distance(input_data)
    result = travel(input_data)
    print(result)


if __name__ == "__main__":
    main()