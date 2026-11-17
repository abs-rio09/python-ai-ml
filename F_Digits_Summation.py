# Read two numbers from one line: "13 12" -> n=13, m=12
x,y = map(int, input().split())

last_digit_of_x = x % 10
last_digit_of_y = y % 10

sum = last_digit_of_x + last_digit_of_y
print(sum)