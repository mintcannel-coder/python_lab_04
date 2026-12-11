from random import Random


def _validate_size(n):
    if type(n) is not int:
        raise TypeError("Количество элементов должно быть целым числом")

    if n < 0:
        raise ValueError("Количество элементов не может быть отрицательным")    

def generate_random(n, seed=None):
    _validate_size(n)
    
    rng = Random(seed)
    return [rng.randint(-n, n) for _ in range(n)]

def generate_sorted(n, seed=None):
    _validate_size(n)

    return [i for i in range(n)]
        
def generate_reversed(n, seed=None):
    _validate_size(n)
    return [i for i in range(n - 1, -1, -1)]

def generate_nearly_sorted(n, seed=None):
    _validate_size(n)

    rng = Random(seed)
    return [rng.randint(i - 2, i + 2) for i in range(n)]

def generate_duplicates(n, seed=None):
    _validate_size(n)

    rng = Random(seed)
    return [rng.randint(0, 9) for _ in range(n)]