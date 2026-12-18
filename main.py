import numpy

print("My favourite food is chimichanga.")

print("Sum 2 numbers")
# input1 = input("First number: ")
# input2 = input("Second number: ")

def add(a, b):
	try:
		c = int(a) + int(b)
		print(f"Sum: {c}")
		return c
	except ValueError:
		print("Please type in actual numbers!")

# add(input1, input2)
