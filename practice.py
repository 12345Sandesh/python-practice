a = float(input('Enter the length of the rectangle: '))
b = float(input('Enter the width of the rectangle: '))

def calculate_area(length,width):
    area = length * width
    return area

print(f'The area of rectangle is {abs(calculate_area(a,b))}')



def calculate_perimeter(length, width):
    perimeter = 2 * (length + width)
    return perimeter

print('The perimeter of rectangle is', calculate_perimeter(a,b))



r = float(input('Input radius'))
pi = 3.14
def calculate_area_circle(radius):
    area_circle = pi * (r ** r)
    return area_circle

print('Area of circle is ', calculate_area_circle(r))


A = int(input('Do you want to calculate Circumference ?( 1/0)'))

if A == int(1):
    c = 2*pi*r
    print('Circumference is', c)
else:
    print('Thank you for feedback')