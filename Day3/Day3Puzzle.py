def get_rows(filename : str) -> list[str]:
    with open(filename, "r", encoding="utf-8") as file:
        row_list = []
        for line in file:
            row_list.append(line.strip())
    return row_list

def find_tree_in_row(line : str, start_pos : int) -> int:
    position = None
    for i in range(len(line))[start_pos+1:]:
        if line[i] == "#":
            position = i
            break
    return position

def find_all_trees_in_row(line : str) -> list[int]:
    start_pos = -1
    trees_on_row = []
    tree_pos = find_tree_in_row(line, start_pos)
    while tree_pos is not None:
        trees_on_row.append(tree_pos)
        tree_pos = find_tree_in_row(line, tree_pos)
    return trees_on_row

def calculate_square_side_length(start_pos : int, end_pos : int) -> int:
    return end_pos - start_pos

def check_bottom_trees(pos_1 : int, pos_2 : int, line : str) -> bool:
    if line[pos_1] == "#" and line[pos_2] == "#":
        return True
    return False

def find_square(row_list : list[str]) -> bool:
    number_of_squares = 0
    for row in range(len(row_list)):
        all_trees_in_row = find_all_trees_in_row(row_list[row])
        for i in range(len(all_trees_in_row)):
            for j in range(len(all_trees_in_row))[i:]:
                if i != j:
                    side_length = calculate_square_side_length(all_trees_in_row[i], all_trees_in_row[j])
                    if row + side_length < len(row_list):
                        if check_bottom_trees(all_trees_in_row[i], all_trees_in_row[j], row_list[row+side_length]):
                            number_of_squares += 1
    return number_of_squares

def main() -> None:
    row_list = get_rows("Day3\\day3Input.txt")
    #print(find_all_trees_in_row(row_list[0]))
    #print(check_bottom_trees(0, 4, row_list[4]))
    print(find_square(row_list))

main()