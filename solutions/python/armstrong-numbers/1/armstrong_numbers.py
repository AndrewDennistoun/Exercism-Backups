def is_armstrong_number(number):
    # Armstrong number is like 153, because:
    # 153 = 1^3 (3 digits in 153) + 5^3 + 3^3 = 1 + 125 + 27 = 153
    
    num_string = str(number)
    num_length = int(len(num_string))

    total = 0
    # For each digit in the number
    for char in str(number):
        digit = int(char)
        # Raise that digit to the power of the number's length, then add to total
        total += pow(digit, num_length)

    # If the total is the same as the original number, you have an Armstrong number
    return total == number
