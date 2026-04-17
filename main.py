from collections import Counter

def count_values(d):
    return dict(Counter(d.values()))

def most_frequent_value(d):
    if not d:
        return None
    return max(d.values(), key=list(d.values()).count)

data = {'a': 1, 'b': 2, 'c': 1, 'd': 2}
print(count_values(data))           # {1: 2, 2: 2}
print(most_frequent_value(data))    # 1 yoki 2 (ikkalasi ham 2 marta)
