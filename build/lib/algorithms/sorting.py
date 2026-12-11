from math import isfinite


def insertion_sort(items: list, key=None) -> list:
    if type(items) is not list:
        raise TypeError("элементы для сортировки должны быть записаны в списке")

    if key is None:
        for item in items:
            if type(item) not in (int, float) or (type(item) is float and not isfinite(item)):
                raise TypeError("все элементы в списке должны быть целыми, либо конечными числами с плавающей точкой")
            
        key = lambda x: x

    if  not callable(key):
        raise TypeError("key должен быть вызываемым объектом")

    sorting_list = items.copy()
    for i in range(1, len(sorting_list)):
        current = sorting_list[i]

        c = i - 1
        while c >= 0 and key(sorting_list[c]) > key(current):
            sorting_list[c], sorting_list[c + 1] = current, sorting_list[c]
            c -= 1
    return sorting_list

def merge_sort(items: list, key=None) -> list:
    if type(items) is not list:
        raise TypeError("элементы для сортировки должны быть записаны в списке")

    if key is None:
        for item in items:
            if type(item) not in (int, float) or (type(item) is float and not isfinite(item)):
                raise TypeError("все элементы в списке должны быть целыми, либо конечными числами с плавающей точкой")
            
        key = lambda x: x

    if not callable(key):
        raise TypeError("key должен быть вызываемым объектом")

    return _merge_sort(items.copy(), key)


def _merge_sort(items: list, key) -> list:
    if len(items) <= 1:
        return items

    middle = len(items) // 2

    left_half = items[:middle]
    right_half = items[middle:]

    return _merge(_merge_sort(left_half, key), _merge_sort(right_half, key), key)

def _merge(left: list, right: list, key) -> list:
    
    result = []
    i, j = 0, 0

    while i < len(left) and j < len(right):
        if key(left[i]) > key(right[j]):
            result.append(right[j])
            j += 1

        else:
            result.append(left[i])
            i += 1

    result.extend(right[j:])
    result.extend(left[i:])

    return result