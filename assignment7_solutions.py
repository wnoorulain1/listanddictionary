

# 1. Sort dictionary by value
d = {1: 2, 3: 1, 2: 4}
print("Ascending:", dict(sorted(d.items(), key=lambda x: x[1])))
print("Descending:", dict(sorted(d.items(), key=lambda x: x[1], reverse=True)))

# 2. Add a key to a dictionary
d = {0: 10, 1: 20}
d[2] = 30
print(d)

# 3. Concatenate dictionaries
dic1={1:10, 2:20}
dic2={3:30, 4:40}
dic3={5:50,6:60}
d = {}
for dic in (dic1, dic2, dic3):
    d.update(dic)
print(d)

# 4. Check if key exists
d = {1:10, 2:20, 3:30}
print(2 in d)

# 5. Iterate over dictionary
for k, v in d.items():
    print(k, v)

# 6. Generate dictionary of x and x*x
n = 5
d = {x: x*x for x in range(1, n+1)}
print(d)

# 7. Merge dictionaries
d1 = {'a': 100, 'b': 200}
d2 = {'c': 300, 'd': 400}
d = d1.copy()
d.update(d2)
print(d)

# 8. Sum all items in dictionary
d = {'a': 100, 'b': 200, 'c': 300}
print(sum(d.values()))

# 9. Multiply all items in dictionary
result = 1
for v in d.values():
    result *= v
print(result)

# 10. Remove a key
d = {1:10, 2:20, 3:30}
d.pop(2)
print(d)

# 11. Sort dictionary by key
d = {3:30, 1:10, 2:20}
print(dict(sorted(d.items())))

# 12. Max and Min value
print(max(d.values()))
print(min(d.values()))

# 13. Remove duplicates from dictionary
d = {'a':1, 'b':2, 'c':1}
print(dict((v,k) for k,v in dict((v,k) for k,v in d.items()).items()))

# 14. Check dictionary empty or not
d = {}
print(len(d)==0)

# 15. Combine two dict adding values for common keys
from collections import Counter
d1 = {'a': 100, 'b': 200, 'c':300}
d2 = {'a': 300, 'b': 200, 'd':400}
d = Counter(d1) + Counter(d2)
print(d)

# 16. Highest 3 values in dictionary
d = {'a':100, 'b':500, 'c':300, 'd':200, 'e':400}
print(sorted(d.values(), reverse=True)[:3])

# 17. Match key values in two dictionaries
x = {'key1': 1, 'key2': 3, 'key3': 2}
y = {'key1': 1, 'key2': 2}
for k in x:
    if k in y and x[k] == y[k]:
        print(f"{k}: {x[k]} is present in both x and y")

# 18. Check if all dictionaries in list are empty
lst = [{},{},{}]
print(all(not d for d in lst))
lst = [{1,2},{},{}]
print(all(not d for d in lst))

# 19. Remove duplicates from list of lists
lst = [[10, 20], [40], [30, 56, 25], [10, 20], [33], [40]]
new_list = []
for l in lst:
    if l not in new_list:
        new_list.append(l)
print(new_list)

# 20. Extend list without append
list1 = [10, 20, 30]
list2 = [40, 50, 60]
print(list2 + list1)

