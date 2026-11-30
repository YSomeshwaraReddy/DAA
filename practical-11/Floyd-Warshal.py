INF = float('inf')

n = int(input("Enter number of vertices: "))
dist = []

print("Enter the adjacency matrix (use INF for no edge):")

for i in range(n):
    while True:
        row = input().split()

        if len(row) != n:
            print(f"Please enter exactly {n} values.")
            continue

        dist.append([
            INF if x.upper() == "INF" else int(x)
            for x in row
        ])
        break

for k in range(n):
    for i in range(n):
        for j in range(n):
            dist[i][j] = min(
                dist[i][j],
                dist[i][k] + dist[k][j]
            )

print("\nShortest distance matrix:")
for row in dist:
    print(*["INF" if x == INF else x for x in row]) 
    