from collections import Counter

with open('input', 'r') as f:
    ids = [int(line.strip()) for line in f]

counter = Counter(ids)
least_common = counter.most_common()[:-4:-1]
result = least_common[0][0] * least_common[1][0] * least_common[2][0]

print(f"Three least common IDs: {[id for id, _ in least_common]}")
print(f"Result: {result}")
