def top_two(arr):
    if arr is not None and len(arr)>=3:
        top_arr = arr[0]
        for i in arr:
            if i > top_arr:
                top_arr = i
        arr.remove(top_arr)
        second_top_arr = arr[0]
        for i in arr:
            if i > second_top_arr and i != top_arr:
                second_top_arr = i
        return top_arr, second_top_arr  
    elif len(arr) == 0:
        return None, None
    elif len(arr) < 3:
        if len(arr) == 2:
            if arr[0] > arr[1]:
                return arr[0], arr[1]
            elif arr[1] > arr[0]:
                return arr[1], arr[0]
            elif arr[0] == arr[1]:
                return arr[0], None
        elif len(arr) == 1:
            return arr[0], None




 