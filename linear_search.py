import matplotlib.pyplot as plt
def linear_search(array, target):
    comparisons = 0
    for element in array:

        comparisons = comparisons + 1

        if element == target:
            return comparisons

    return comparisons

input_sizes = [10, 100, 500, 1000, 5000, 10000, 20000, 50000]

comparisons_list = []

for n in input_sizes:

    array = list(range(n))
    target = n - 1
    comparisons = linear_search(array, target)
    comparisons_list.append(comparisons)

    print("Input Size:", n)
    print("Comparisons:", comparisons)
    print("------------------------")
plt.plot(input_sizes, comparisons_list, marker="o")

plt.xlabel("Input Size (n)")
plt.ylabel("Number of Comparisons")

plt.title("Linear Search Time Complexity")

plt.grid(True)

plt.show()