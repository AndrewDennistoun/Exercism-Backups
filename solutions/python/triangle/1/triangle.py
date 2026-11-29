def is_triangle(sides):
    if len(sides) != 3 or 0 in sides:
        return False

    a = sides[0]
    b = sides[1]
    c = sides[2]

    return all([a + b >= c, a + c >= b, b + c >= a])

def equilateral(sides):
    a = sides[0]
    b = sides[1]
    c = sides[2]
    
    return all([is_triangle(sides), a == b, b == c])

def isosceles(sides):
    a = sides[0]
    b = sides[1]
    c = sides[2]
    
    return is_triangle(sides) and (a == b or a == c or c == b)

def scalene(sides):
    a = sides[0]
    b = sides[1]
    c = sides[2]
    
    return all([is_triangle(sides), a != b, b != c, a != c])


    

    