# 01-three-algorithms.py
# Topic: Algorithms — three ways to solve the same problem (Formula, Loop, Double Loop)
# Same answer every time, but the number of steps is different

# 4 students in a contest: student 1 earns 1 pt, student 2 earns 2 pts, student 3 earns 3 pts, student 4 earns 4 pts
n = 4

guess = input("Total points: 1 + 2 + 3 + 4 = ")

input("Formula: one calculation.  Press Enter to run ")
total = n * (n + 1) // 2
print("  total =", total, "  steps = 1")

input("Loop: adds one student at a time.  Press Enter to run ")
total = 0
for student in range(1, n + 1):
    total += student
print("  total =", total, "  steps =", n)

input("Double Loop: counts every single point.  Press Enter to run ")
total = 0
steps = 0
for student in range(1, n + 1):
    for point in range(1, student + 1):
        total += 1
        steps += 1
print("  total =", total, "  steps =", steps, "  your guess was:", guess)




# 02-steps-at-scale.py
# Topic: Time Complexity — how steps grow as n gets bigger
# Double Loop at n = 4 took 10 steps. Watch what happens as n grows.

input("Double Loop at n = 4 took 10 steps.  Watch it grow.  Press Enter ")
for n in [10, 100, 1000]:
    input("n = " + str(n) + "   Press Enter ")
    print("  steps =", n * (n + 1) // 2)




# 03-list-in-memory.py
# Topic: Space Complexity — how much memory an algorithm uses
# List stores every score in memory, so memory grows as n grows (On space)

n = 4

# List stores every score in memory  —  memory grows with n
guess = input("Predict: how many items in the List for n = 4? ")
points = list(range(1, n + 1))
print("  your guess:", guess, "  List:", points, "  items:", len(points))

input("Predict: what happens to List size as n grows? Press Enter ")
for size in [4, 10, 100, 1000]:
    print(f"n = {size:<5}  List uses {size:>5} items in memory")
