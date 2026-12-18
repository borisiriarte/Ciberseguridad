#Lists: it is a value that contains an ordered sequence of other values(number, texts, booleans and even another lists) closed inbetween brackets and separeted by a coma
ports = [21, 22, 80 ,408, 1004893]
print(ports[0], ports[1], ports[-1], ports[1:4], sep=" - ")

#lists of other list
access_matrix = [
    ["ana", "admin", True],
    ["Luis", "invitado", False]
]

print(access_matrix[0][1])
print(access_matrix[1][2])

eggs = [1,2,3]

del eggs[2]
eggs.append(4)
print(eggs)

#overwrite
eggs = [4,5,6]
print(eggs)

#Modifying a copy of a list changes the original list too.
spam = [0,1,2,3,4,5]
cheese = spam
print(cheese)
cheese[3] = 98

print(spam)
#If you want a independent copy, use copy.copy() o [:]
import copy
original = [1, 2, 3, 4, 5]
independent = copy.copy(original)
independent.append(32)

print(original)
print(independent)

origin = ["hello", "bye", "are you ok?"]
newButIndependent = origin[:]
newButIndependent.append("sdf")
print(origin)
print(newButIndependent)

#Methods
servers = ["web-01", "db-01", "auth-01"]
#search position
idx = servers.index("db-01")
# Add at the end or inserting in an especific position
servers.append("log-01")
servers.insert(1, "proxy-01")

#Delete by value(delete the first coincidence)
servers.remove("proxy-01")

#sort in place
numbers = [73, 23, 1, 54, 100, 14]
numbers.sort()
print(numbers)
numbers.sort(reverse=True)
print(numbers)

#Tuplas y strings

config_const = ("123.0.1.1", 5647)
print(config_const[0])
token = "ABC-123"
print(token[1])
print("123" in token)


#Excercises
print("-------------------------------")
print(len(""))
print("   ".strip())

print("".isspace())
print("asdf".isspace())
print(" sdfs ".strip())
print("SFCSDsdfSD".lower())
numbers = [1, 2, 2, 3, 1, 4]
uniques = list(dict.fromkeys(numbers))
print(uniques)

uniques_1 = []

for number in numbers:
    if number not in uniques_1:
        uniques_1.append(number)

print(uniques_1)

items = [[1, 2], [3, 4], [1, 2]]
unicos = []

for item in items:
    if item not in unicos:
        unicos.append(item)

print(unicos)


listOfEvents = ['  Login_OK ', 'ERROR_AUTH', 'login_ok', '', 'timeout  ', 'ERROR_AUTH']

def cleanLogs(array):
    newListOfEvents = []
    for event in array:
        currentEvent = event.strip().lower()
        if currentEvent:
            newListOfEvents.append(currentEvent)


    return list(dict.fromkeys(newListOfEvents))

print(cleanLogs(listOfEvents))

def clean_logs(events):
    clean_events = []

    for event in events:
        # 1. Limpiamos espacios y pasamos a minúsculas
        cleaned = event.strip().lower()
        # 2. Verificamos que no esté vacío y que no esté repetido
        if cleaned and cleaned not in clean_events:
            clean_events.append(cleaned)

    return clean_events

print(clean_logs(listOfEvents))

# [1,2,3,4,5] --- [1,2,3] [4, 5] --- [4, 5, 1, 2, 3] postive step
# [1,2 3, 4, 5] --- [1,2] [3, 4, 5] --- [3, 4, 5, 1, 2]
print ("------Excersice Two------")
letras = [1,2,3,4,5]
print(letras[0:3])
print(letras[3:])
print(letras[0:1])
print(letras[1:])
print(-2 % len(letras))
print(letras[0:-2])
print(letras[-2:])
print(letras[0:3])
print(letras[3:])
print("-------------")

def rotate_lists(elements, steps):
    steps = steps % len(elements)

    if steps <= 1:
        return elements

    elements[:] = elements[-steps:]+ elements[:-steps]
    return elements

print ("------Excersice Three------")
print(not [])

words = ["a","b", "c", "d"]
words_1= ["a","b", "c", "d", 5]

def format_legible_list(array):
    try:
        if  not isinstance(array, list):
            raise TypeError("Parameter must be a list")

        if not all(isinstance(x, str) for x in array):
            raise TypeError("All elements inside the list must be texts(Strings)")

        if not array:
            return ""
        if len(array) == 1:
            return array[0]
        if len(array) == 2:
            return f"{array[0]} y {array[1]}"


    except TypeError as e:
        print(f"Type error: {e}")
        return None


    return f"{", ".join(array[:-1])} y {array[-1]}"
print(format_legible_list(["s", "a"]))

array = [3, 1, 7, 5]
lista = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
lista_1 = []
def maximum_addition(numbers):
    if not numbers:
        return

    pointer_temp = 0
    pointer_init = 0
    pointer_end = 0

    current_addition = numbers[0] #
    maximum_total_addition= numbers[0] #

    for i in range (1, len(numbers)):
        if numbers[i] > current_addition + numbers[i]:
            current_addition = numbers[i]
            pointer_temp = i
        else:
            current_addition += numbers[i]

        if current_addition > maximum_total_addition:
            maximum_total_addition = current_addition
            pointer_init = pointer_temp
            pointer_end = i

    return (maximum_total_addition, pointer_init, pointer_end)

print(maximum_addition(array))
print(maximum_addition(lista))
print(maximum_addition(lista_1))
print([-8, -3, -6, -1, -4])


# 1st. we need to know it the grid is empty or if it has empty or if some of it subgrid isn't empty
# 2nd. there is only one item the just return grid
# 3rd. Verify all row are the same size

def transpose(grid):
    if not grid or not grid[0]:
        return None

    if len(grid) == 1:
        return grid

    number_rows = len(grid)
    number_cols = len(grid[0])
    print(number_rows, number_cols, "///")

    for row in grid[1:]:
        if len(row) != number_cols:
            return None

    transposed_grid = []

    print("inicio")
    for j in range(number_cols):
        new_row = []
        for i in range(number_rows):
            new_row.append(grid[i][j])
        transposed_grid.append(new_row)

    print("fin")

    return transposed_grid

#[[1, 2, 3],
# [4, 5, 6]]

# i0j1  i0j2 i0j3
# i1j1  i1j2 i1j3


print(transpose([[1,2,3],[4,5,5]]), "/one")
print(transpose([[1]]), "/two")

print("New Excercise")
def create_safety_table(rows, cols, init_value= 0):
    matrix = []

    for i in range(rows):
        row = []
        for j in range(cols):
            row.append(init_value)
        matrix.append(row)

    return matrix

def modify_specific_cell(a, b, matrix, new_value):
    matrix[a][b] = new_value
    return matrix

matrix_1 = create_safety_table(3, 4)
print(modify_specific_cell(2 , 3, matrix_1, 88))
print(modify_specific_cell(1 , 3, matrix_1, 4))
print(modify_specific_cell(0 , 1, matrix_1, 4))

print("Excersise number 7")

#Ordered intersection without duplicates between two lists
lista_a = [4, 2, 7, 2, 9, 4, 1, 7]
lista_b = [2, 8, 4, 10, 7, 2, 5]

print(lista_a[4] in lista_b, "sss")

def common_elements(array_a, array_b):
    merged_but_no_mixed = []

    for item in array_a:
        if item in array_b and item not in merged_but_no_mixed:
            merged_but_no_mixed.append(item)

    return merged_but_no_mixed

print(common_elements(lista_a, lista_b))

print("Excersise number 8")

seq = ['A', 'A', 'A', 'B', 'B', 'A']

def compress_sequence(sequence):
    dual_matrix = []
    for item in sequence:
        (key, value) = item, sequence.count(item)
        if (key, value) not in dual_matrix:
            dual_matrix.append( (key, value))


    return dual_matrix

print(compress_sequence(seq))

from collections import Counter

def comp_sequence(sequence):
    counter = Counter(sequence)
    return [(item, counter[item]) for item in  dict.fromkeys(sequence)]

print(comp_sequence(seq))

print("Excersise number 9")

people = ['Ana', 'Luis', 'Sofía', 'Mateo', "Carlos", "Eddy"]
def delete_in_round(players, k):
    if not players: return []
    if k < 1: raise ValueError("k must be at least 1")

    active = players.copy()
    losers = []
    pointer = 0

    while len(active) > 1:
        pointer = (pointer + (k -1)) % len(active)
        losers.append(active.pop(pointer))

    return f"Eliminated: {losers}", f"winner: {active}"

print(delete_in_round(people, 3))

import random
from collections import Counter

def simulate_streaks(number_of_tosses):
    if not isinstance(number_of_tosses, int): return None
    if number_of_tosses <= 0: return None
    # if number_of_tosses == 1: return None


    list_of_tosses = []

    for i in range(number_of_tosses):
        list_of_tosses.append(random.randint(0, 1))
    print("----------", list_of_tosses)

    counter = Counter(list_of_tosses)
    print(counter, "this")

    a =  counter.most_common(1)

    if a[0][0] == 1:
        msg = "Heads"
        rate_of_heads = (a[0][1]/number_of_tosses)* 100
    else:
        msg = "tails"
        rate_of_heads = ((number_of_tosses-a[0][1] )/ number_of_tosses)* 100

    return f"The longest toss is: {msg}, and the rate of heads is: {round(rate_of_heads, 2)}"


print(simulate_streaks(20))
