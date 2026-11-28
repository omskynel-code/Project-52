print("\n****** STAR PYRAMID ****** ")
star_rows = int(input("How many rows do you want? "))

for row in range(1, star_rows + 1):
    for space in range(star_rows - row):
        print(" ", end="")
    for star in range(row):
        print("* ", end="")
    print()

print(" ****** FLOYD'S NUMBER TRIANGLE ******")

triangle_rows = int(input("Enter the triangle height: "))
value = 1

for row in range(1, triangle_rows + 1):
    for column in range(row):
        print(value, end="  ")
        value += 1
    print()

print("\n****** DIAMOND NUMBER PATTERN ******")

diamond_rows = int(input("Enter the diamond size: "))

top_rows = (diamond_rows + 1) // 2

for row in range(1, top_rows + 1):
    for space in range(top_rows - row):
        print(" ", end="")

    number = 1
    for column in range(2 * row - 1):
        print(number, end="")
        number += 1
    print()

for row in range(top_rows - 1, 0, -1):
    for space in range(top_rows - row):
        print(" ", end="")

    number = 1
    for column in range(2 * row - 1):
        print(number, end="")
        number += 1
    print()

print("\n****** PATTERN GENERATION FINISHED ******")
print("All three patterns have been successfully displayed!")