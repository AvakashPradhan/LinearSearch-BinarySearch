import matplotlib.pyplot as plt
def binary_search(array, target):

    comparisons = 0

    left = 0
    right = len(array) - 1

    while left <= right:

        middle = (left + right) // 2

        comparisons = comparisons + 1

        if array[middle] == target:
            return comparisons

        elif array[middle] < target:
            left = middle + 1

        else:
            right = middle - 1

    return comparisons
input_sizes = [10, 100, 500, 1000, 5000, 10000, 20000, 50000, 100000]

comparisons_list = []
for n in input_sizes:
    array = list(range(n))
    target = n - 1
    comparisons = binary_search(array, target)
    comparisons_list.append(comparisons)

    print("Input Size:", n)
    print("Comparisons:", comparisons)
    print("------------------------")

plt.plot(input_sizes, comparisons_list, marker="o")

plt.xlabel("Input Size (n)")
plt.ylabel("Number of Comparisons")

plt.title("Binary Search Time Complexity")

plt.grid(True)

plt.show()
