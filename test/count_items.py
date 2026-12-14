def count_items(lst):
    if lst is None or len(lst) == 0:
        return {}
    list_count = {}
    for i in lst:
        c=0
        if i in list_count:
            continue
        for j in lst:
            if i==j :
                c+=1
        list_count[i] = c
    return list_count


lst = []
n = int(input("Enter the number of elements in the list: "))
for i in range(n):
    element = input(f"Enter element {i+1}: ")
    lst.append(element)
print(f"after counting the items in the list {lst} we have : {count_items(lst)}")