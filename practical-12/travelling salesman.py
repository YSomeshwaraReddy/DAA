from itertools import permutations

n = int(input("Enter number of cities: "))

print("Enter the cost matrix:")
cost = []

for i in range(n):
    row = list(map(int, input().split()))
    cost.append(row)

min_cost = float('inf')
best_path = []

# Start from city 0
for path in permutations(range(1, n)):
    tour = (0,) + path + (0,)
    total_cost = 0

    for i in range(n):
        total_cost += cost[tour[i]][tour[i + 1]]

    if total_cost < min_cost:
        min_cost = total_cost
        best_path = tour

print("\nMinimum cost:", min_cost)
print("Optimal path:", " -> ".join(str(city + 1) for city in best_path))