with open("./2026/2/input/input.txt", "r", encoding="utf-8") as file:
    content = file.read()

path = "roygbv"
curr = content[0]
distance = 0

for char in content:

    curr_index = path.index(curr)
    move_index = path.index(char)

    if char == curr:
        distance += len(path)
    elif move_index > curr_index:
        distance += move_index - curr_index
        curr = char
    else:
        distance += len(path) - (curr_index - move_index)
        curr = char

print(distance)
        


