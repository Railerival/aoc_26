from pathlib import Path

INPUT_DIR = "/home/rai/Desktop/dev_folder/Dev/Python/aoc_26/assets/day_1_part1_input.txt"
INPUT_PATH = Path(INPUT_DIR)

with open(INPUT_PATH, "r") as file:
    object_list = [int(line.strip()) for line in file if line.strip()]

print(object_list)
object_counter_dict = {}

def update_counter():
    """adds item if not present or increments the counter"""
    for item in object_list:
        if item in object_counter_dict:
            object_counter_dict[item] += 1     
        else:
            object_counter_dict[item] = 1

update_counter()
object_counter_dict = dict(sorted(object_counter_dict.items(), key=lambda item: item[1], reverse=True))
print(object_counter_dict)
count = 3
pdt = 1
for entry in object_counter_dict:
    if count == 0:
        break
    else:
        count -= 1
        pdt = int(entry) * pdt
        
print(pdt)