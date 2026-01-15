# 1. Add item to tuple
my_tuple = (1, 2, 3)
item_to_add = 4
temp_list = list(my_tuple)
temp_list.append(item_to_add)
new_tuple = tuple(temp_list)
print(new_tuple)

# 2. Sum list items
numbers = [5, 10, 15, 20]
total = 0
for num in numbers:
    total += num
print(total)

# 3. Multiply list items
numbers = [2, 3, 4]
result = 1
for num in numbers:
    result *= num
print(result)

# 4. Smallest number in list
numbers = [10, 3, 25, 1, 7]
smallest = numbers[0]
for num in numbers:
    if num < smallest:
        smallest = num
print(smallest)

# 5. Largest number in list
numbers = [10, 3, 25, 1, 7]
largest = numbers[0]
for num in numbers:
    if num > largest:
        largest = num
print(largest)

# 6. Count strings length >= 2
words = ["hi", "a", "hello", "no", "on"]
count = 0
for word in words:
    if len(word) >= 2:
        count += 1
print(count)

# 7. Clone a list
original = [1, 2, 3, 4]
cloned = original[:]
print(cloned)

# 8. Remove item from set
my_set = {1, 2, 3, 4, 5}
my_set.discard(3)
print(my_set)

# 9. Check subset
set1 = {1, 2}
set2 = {1, 2, 3, 4}
result = set1.issubset(set2)
print(result)

# 10. Clear set
my_set = {1, 2, 3}
my_set.clear()
print(my_set)

# 11. Max and Min in set
my_set = {10, 3, 25, 1, 7}
temp_list = list(my_set)
maximum = temp_list[0]
minimum = temp_list[0]
for num in temp_list:
    if num > maximum:
        maximum = num
    if num < minimum:
        minimum = num
print("Max:", maximum)
print("Min:", minimum)

# 12. Index in tuple
my_tuple = (10, 20, 30, 40)
index_value = my_tuple.index(30)
print(index_value)

# 13. Tuple to dictionary
my_tuple = (("a", 1), ("b", 2), ("c", 3))
my_dict = dict(my_tuple)
print(my_dict)

# 14. Unzip list of tuples
pairs = [(1, 2), (3, 4), (5, 6)]
list1, list2 = zip(*pairs)
print(list(list1))
print(list(list2))

# 15. Reverse tuple
my_tuple = (1, 2, 3, 4, 5)
reversed_tuple = my_tuple[::-1]
print(reversed_tuple)

# 16. List of tuples to dictionary
pairs = [("a", 1), ("b", 2), ("c", 3)]
my_dict = dict(pairs)
print(my_dict)

# 17. Replace last value in tuples
data = [(10, 20, 40), (40, 50, 60), (70, 80, 90)]
new_list = []
for item in data:
    temp_list = list(item)
    temp_list[-1] = 100
    new_list.append(tuple(temp_list))
print(new_list)

# 18. Sort tuple by float
items = (("item1", 10.5), ("item2", 5.7), ("item3", 8.9))
sorted_items = sorted(items, key=lambda x: x[1])
print(sorted_items)

# 19. Longest word
words = ["hi", "hello", "fantastic", "world"]
longest = words[0]
for word in words:
    if len(word) > len(longest):
        longest = word
print(longest)

# 20. Merge dictionaries
d1 = {"a": 1, "b": 2}
d2 = {"c": 3, "d": 4}
result = d1.copy()
result.update(d2)
print(result)

# 21. Sum dictionary values
data = {"a": 10, "b": 20, "c": 30}
total = 0
for value in data.values():
    total += value
print(total)

# 22. Sum nested dictionary scores
scores = {
    "student1": {"math": 80, "science": 90},
    "student2": {"math": 75, "science": 85},
    "student3": {"math": 92, "science": 88},
}
total = 0
for student_data in scores.values():
    for score in student_data.values():
        total += score
print(total)