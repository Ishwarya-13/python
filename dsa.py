numbers = [10, 25, 7, 40, 15]

largest = numbers[0]

for i in numbers:
    if i > largest:
        largest = i

print("Largest number:", largest)
numbers = [12, 5, 30, 2, 18]

smallest = numbers[0]

for i in numbers:
    if i < smallest:
        smallest = i

print("Smallest number:", smallest)
numbers = [10, 20, 30, 40, 50]

total = 0

for i in numbers:
    total += i

print("Total:", total)
numbers = [1, 2, 3, 4, 5, 6]

even = 0
odd = 0

for i in numbers:
    if i % 2 == 0:
        even += 1
    else:
        odd += 1

print("Even:", even)
print("Odd:", odd)
numbers = [1, 2, 3, 4, 5]

reversed_array = []

for i in range(len(numbers) - 1, -1, -1):
    reversed_array.append(numbers[i])

print(reversed_array)
numbers = [10, 50, 20, 40, 30]

largest = numbers[0]
second = numbers[0]

for i in numbers:
    if i > largest:
        second = largest
        largest = i
    elif i > second and i != largest:
        second = i

print("Second largest:", second)
numbers = [1, 2, 2, 3, 4, 4, 5]

result = []

for i in numbers:
    if i not in result:
        result.append(i)

print(result)
numbers = [1, 2, 2, 3, 2, 4, 5]

target = 2
count = 0

for i in numbers:
    if i == target:
        count += 1

print("Count:", count)
numbers = [0, 1, 0, 3, 12]

result = []

for i in numbers:
    if i != 0:
        result.append(i)

zeros = len(numbers) - len(result)

for i in range(zeros):
    result.append(0)

print(result)
a = [1, 2, 3, 4, 5]
b = [3, 4, 5, 6, 7]

common = []

for i in a:
    if i in b and i not in common:
        common.append(i)

print(common)


