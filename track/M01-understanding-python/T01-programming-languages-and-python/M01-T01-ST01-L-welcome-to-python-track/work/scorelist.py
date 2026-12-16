scores=[]

for i in range(10):
    value=int(input())
    scores.append(int(input()))
search_value=int(input())

print(f"Highest Scores: {max(scores)}")
print(f"Lowest scores: {min(scores)}")
print(f"Sum: {sum(scores)}")