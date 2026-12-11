def gcd_iterative(a: int, b: int) -> int:
    if type(a) is not int or type(b) is not int:
        raise TypeError("НОД может вычислятся только из двух целых чисел")
    
    a, b = abs(a), abs(b)
    
    while b != 0:
        a, b = b, a % b
    
    return a

def gcd_recursive(a: int, b: int) -> int:
    if type(a) is not int or type(b) is not int:
        raise TypeError("НОД может вычислятся только из двух целых чисел")

    a, b = abs(a), abs(b)
    
    if b == 0:
        return a
    
    return gcd_recursive(b, a % b)