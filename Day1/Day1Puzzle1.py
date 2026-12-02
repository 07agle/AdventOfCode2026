import copy

#Day1\day1Input.txt
def find_number_of_ids(filename : str) -> dict:
    with open(filename, "r", encoding="utf-8") as file:
        id_dict = {}
        for line in file:
            dict_id = line.strip()
            if dict_id in id_dict:
                id_dict[dict_id] += 1
            else:
                id_dict[dict_id] = 1
    return id_dict

def find_biggest_values(id_dict : dict, ammount : int) -> list[str]:
    max_value = 0
    max_key = None
    max_value_list = []
    #Basfall
    if ammount == 0:
        return max_value_list

    for key, value in id_dict.items():
        if value > max_value:
            max_value = value
            max_key = key
    max_value_list.append(max_key)
    copy_dict = id_dict.copy()
    copy_dict.pop(max_key)
    max_value_list.extend(find_biggest_values(copy_dict, ammount-1))
    return max_value_list

def find_smallest_values(id_dict : dict, ammount : int) -> list[str]:
    min_value = float('inf')
    min_key = None
    min_value_list = []
    #Basfall
    if ammount == 0:
        return min_value_list

    for key, value in id_dict.items():
        if value < min_value:
            min_value = value
            min_key = key
    min_value_list.append(min_key)
    copy_dict = id_dict.copy()
    copy_dict.pop(min_key)
    min_value_list.extend(find_smallest_values(copy_dict, ammount-1))
    return min_value_list

def multiply_ids(id_list : list[str]) -> int:
    total = 1
    for item in id_list:
        total *= int(item)
    return total

print(f"Puzzle 1: {multiply_ids(find_biggest_values(find_number_of_ids("Day1\\day1Input.txt"), 3))}")
print(f"Puzzle 2: {multiply_ids(find_smallest_values(find_number_of_ids("Day1\\day1Input.txt"), 3))}")