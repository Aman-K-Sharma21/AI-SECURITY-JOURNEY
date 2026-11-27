# A program that checks if a number is even or odd

number = int(input("Enter a number : "))

even_or_odd = "even" if number%2 ==0 else "odd"

print(f"The number {number} is {even_or_odd}")