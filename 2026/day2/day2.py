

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


def travel(program: list, start: str = 'r') -> int:
    movement, pos = 0, start

    for wp in program:
        movement += waypoint_matrix[pos][waypoints.index(wp)]
        pos = wp
    return movement


def rearrange_input_for_max_distance(input_data: list, start: str = 'r') -> list:
    weights = waypoint_matrix[start]
    return sorted(input_data, key=lambda wp: weights[waypoints.index(wp)], reverse=True)


def main():
    input = read_waypoint_data("day2/inputdata.txt")
    #input = "rybryb" # 32
    #input = "vrvbvg" # 33
    input_data = [s.lower() for s in input]

    rearranged_input = rearrange_input_for_max_distance(input_data)
    result = travel(rearranged_input)
    print(result)


if __name__ == "__main__":
    main()