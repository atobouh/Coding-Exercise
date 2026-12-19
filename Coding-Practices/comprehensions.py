logs = [
    "[INFO] Server started",
    "[ERROR] Port 8080 already in use",
    "[WARN] Low disk space",
    "[ERROR] Database timeout after 30s",
    "[INFO] Healthcheck OK",
]

#['port 8080 already in use', 'database timeout after 30s']
err_logs = [n.strip("[ERROR]") for n in logs if "[ERROR]" in n ] 

print(err_logs) # correct 

#better Solution 
#err_logs = [n[9:].lower() for n in logs if n.startswith("[ERROR] ")]


#exercise 2

scores = [92, 45, 78, 30, 88, 60]
"""
Build a new list where every score $\ge 60$ becomes 
"PASS" and anything below becomes "FAIL".
 (Bonus: keep the original number if it's $\ge 60$, and replace failures with 0.)
Target: ['PASS', 'FAIL', 'PASS', 'FAIL', 'PASS', 'PASS']
"""

pass_filter = ["PASS" if score >= 60 else "FAIL" for score in scores]

print(pass_filter)
"""
Mental model to remember
Filter out items $\rightarrow$ if goes after for: [x for x in items if cond]
Transform every item $\rightarrow$ if/else goes before for (as one expression): [a if cond else b for x in items]
Both $\rightarrow$ [a if cond else b for x in items if filter_cond]
"""

#exercise 3
matrix = [[1, 2, 3], [4], [], [5, 6]]
#target[2, 4, 6]
even_matrix = [m for n in matrix for m in n if (m % 2 == 0)]
print(even_matrix)#correct

#Exercise 4
grid = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]
#target [[1, 4, 7], [2, 5, 8], [3, 6, 9]]

print (type(grid[0]))
print(grid[0][0])
transposed = [[row[col] for row in grid] for col in range(len(grid[1]))]
print(transposed)
#target = [[j[0],b[0],c[0]] for j in grid[] for b in grid for c in grid[:2]]
#print(target)


for col in range(len(grid[1])):
    print(col)
"""
the job her is to actually play with for loop priority 
1-for executes first and finishes before the second
ones is checked but in this case for every loop ,
info is within the second loop, hope you understand it when reading
"""

tokens = ["a1", "b2", "c3", "a1", "d4", "b2", "e5", "a1"]
#target = [a1,b2] append duplicates
# this my take
seen = set()
for token in tokens:
    count = 0
    for i in range(len(tokens)):
        if token == tokens[i]:
            count += 1
    if count >= 2:
        seen.add(token)

#this ai comprehension mode but with O(n^2) complexity
seen = {
    token
    for token in tokens
    if sum(1 for other in tokens if other == token) >= 2
}
print(seen)