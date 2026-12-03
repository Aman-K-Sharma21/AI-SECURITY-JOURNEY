# Take a list of 5 numbers, print the largest and smallest

numbers = [2,4,1,6,8]

greatest = numbers[1]
smallest = numbers[1]
for i in numbers:
    
    if i > greatest:
        greatest = i
    if i < smallest:
        smallest = i

print(f"Largest number is {greatest} and smallest number is {smallest}")