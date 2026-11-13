x = 1
#float(input('enter the x-axis'))

if x >= 0:
    y = 2*x-2
    print('The y-axis of y = 2x-2 is ', y)


x1 = 2
x2 = 3
y1 = 2
y2 = 4

slope = y2 - y1 / x2 - x1
print('The slope of the circle is ', slope)


#step1 

diff1 = x2 - x1 
diff2 = y2 - y1

#step2

power_of_diff1 = diff1 ** 2
power_of_diff2 = diff2 **2

#step3

sum_of_power_of_diff = power_of_diff1 + power_of_diff2


#step4

Ecludian_distance = sum_of_power_of_diff ** 0.5
print('The Ecludian distance is ',Ecludian_distance)





#Falsy comaprison statement


print(len('Python'))
print(len('dragon'))

print(len('python') != len('dragon'))

print('on' in 'python' and 'on' in 'dragon')


sentence = 'I hope this course is not full of jargon'
print('jargon' in sentence)

print('on' not in 'python' and 'on' not in 'dragon')


text = 'python'
int = len('python')
print(int)
float = float(int)
print(float)
string = str(float)
print(string)