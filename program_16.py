my_list = [10, 20, 10, 30, 20, 40, 30, 50]
unique_list = []
for num in my_list:
    if num not in unique_list:
        unique_list.append(num)
print("Original List : ", my_list)
print("The unique elements in the list are: ", unique_list)
