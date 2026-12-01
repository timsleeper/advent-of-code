from collections import Counter

with open('input', 'r') as f:
    ids = [int(line.strip()) for line in f]

counter = Counter(ids)
most_common = counter.most_common(3)
result = most_common[0][0] * most_common[1][0] * most_common[2][0]

print(f"Three most common IDs: {[id for id, _ in most_common]}")
print(f"Result: {result}")
