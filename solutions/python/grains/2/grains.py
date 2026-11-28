def square(number):
    # It's 2^(number - 1)

    if number < 1 or number > 64:
        raise ValueError("square must be between 1 and 64")
    
    return pow(2, number-1)


def total():
    total_grains = 0

    for count in range(1, 65):
        total_grains += square(count)

    return total_grains
