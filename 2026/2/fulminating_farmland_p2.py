with open("./2026/2/input/input.txt", "r", encoding="utf-8") as file:
    content = file.read()

path = "roygbv"
curr = content[0]
distance = 0

counts = {}

for char in content:
    counts[char] = counts.get(char, 0) + 1

for i in range(len(path)):
    if i != 0:
        curr = path[-i]

    try:
        distance += counts[curr] * len(path) - 6
        distance += 5
    except:
        pass

#First Attempt
# for i in range(len(path)):

#     distance += counts[curr] * len(path) - 6

#     counts.pop(curr, None)

#     if (len(counts) == 0):
#         break

#     curr_index = path.index(curr)

#     move = 0
#     best_char = None

#     for j in counts.keys():

#         possible_char = j
#         possible_index = path.index(possible_char)

#         if possible_index > curr_index:
#             temp_move = possible_index - curr_index
            
#         else:
#             temp_move = len(path) - (curr_index - possible_index)

#         if (temp_move > move):
#             move = temp_move
#             best_char = possible_char


#     distance += move
#     curr = best_char
        

print(distance)
    
