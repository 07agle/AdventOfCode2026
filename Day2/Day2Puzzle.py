def get_waypoints(filename : str) -> list[str]:
    with open(filename, "r", encoding="utf8") as input_file:
        waypoint_list = []
        input_string = input_file.readline()
        for char in input_string:
            waypoint_list.append(char)
    return waypoint_list

def calculate_distance_to_next_waypoint(start : str, waypoint : str) -> int:
    pattern = ["r", "o", "y", "g", "b", "v", "r", "o", "y", "g", "b", "v"]
    distance = 0
    index = 0

    for color in pattern:
        if start != color:
            index += 1
        else:
            break
    for i in range(index+1, len(pattern)):
            distance += 1
            if pattern[i] == waypoint:
                return distance
    return distance

def calculate_total_distance(waypoint_list : list[str]) -> int:
    total_distance = 0
    for i in range(len(waypoint_list)):
        if i == 0:
            total_distance += calculate_distance_to_next_waypoint("r", waypoint_list[i])
        else:
            total_distance += calculate_distance_to_next_waypoint(waypoint_list[i-1], waypoint_list[i])
    return total_distance


def calculate_total_distance_part2(waypoint_list : list[str]) -> int:
    total_distance = 0
    robot_position = "r"
    while waypoint_list:
        next_waypoint = find_next_waypoint(robot_position, waypoint_list)
        total_distance += calculate_distance_to_next_waypoint(robot_position, next_waypoint)
        robot_position = next_waypoint
        waypoint_list.remove(next_waypoint)
    return total_distance

#roygbv 
def find_next_waypoint(current_position : str, waypoint_list : list[str]) -> str:
    pattern = ["r", "o", "y", "g", "b", "v"]
    next_position = None
    distance = 0
    for colour in pattern:
        if colour in waypoint_list:
            next_distance = calculate_distance_to_next_waypoint(current_position, colour)
            if next_distance > distance:
                distance = next_distance
                next_position = colour
    return next_position

def main():
    new_list = get_waypoints("Day2\\day2input.txt").copy()
    print("Day 2 Puzzle 1: ",calculate_total_distance(new_list))
    print("Day 2 Puzzle 2: ",calculate_total_distance_part2(new_list))

main()