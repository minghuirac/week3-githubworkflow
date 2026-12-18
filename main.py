import numpy

print("My favourite food is chimichanga.")

print("Sum 2 numbers")
# input1 = input("First number: ")
# input2 = input("Second number: ")

def subtract(a, b):
	try:
		c = int(a) - int(b)
		print(f"Result: {c}")
		return c
	except ValueError:
		print("Please type in actual numbers!")

# subtract(input1, input2)

print("axel is thinking of logging into a secret clubhouse.")
