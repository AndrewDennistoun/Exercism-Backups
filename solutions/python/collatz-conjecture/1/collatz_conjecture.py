def steps(number):
    if number <= 0:
        raise ValueError("Only positive integers are allowed")


    current_num = number

    num_steps = 0
    while current_num != 1:
        if current_num % 2 == 0:
            current_num = current_num / 2
        elif current_num % 2 == 1:
            current_num = current_num * 3 + 1
        num_steps += 1

    return num_steps
    
        

    
