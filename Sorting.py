full_name = "SAMANTHA NECOLE BARBADILLO"

unsorted_array = []

for letter in full_name:
    if letter.isalpha():
        if letter not in unsorted_array:
            unsorted_array.append(letter)

sorted_array = unsorted_array[:]

for i in range(1, len(sorted_array)):
    key = sorted_array[i]
    j = i - 1

    while j >= 0 and sorted_array[j] > key:
        sorted_array[j + 1] = sorted_array[j]
        j = j - 1

    sorted_array[j + 1] = key

print("Full Name      :", full_name)
print("Unsorted Array :", unsorted_array)
print("Sorted Array   :", sorted_array)