n=int(input("Enter the number of elements in the list: "))
my_list = list(map(int,input("Enter the array elements:").split()))
element = int(input("Enter the element to find its last occurrence: "))
last_index = 0
for i in range(len(my_list)):
    if my_list[i] == element:
        last_index = i 
if last_index != -1:
    print(f"The last occurrence of {element} is at index {last_index}.")
else:
    print(f"{element} is not in the list.")
