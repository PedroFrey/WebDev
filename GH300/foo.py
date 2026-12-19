def calculate_sum(a,b):
    return a + b

def total(*args):
    return sum(args)

def calculate_average(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)  