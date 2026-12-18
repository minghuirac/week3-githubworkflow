import main

def checkfunc(func, a, b):
	if isinstance(func(a, b), int):
#		print(f"Sum: {func(a, b)}")
		print("PASS")
	else:
		print("FAIL")

# checkfunc(add, "e", 4)
# checkfunc(main.subtract, 19, 4)
# checkfunc(main.subtract, -19, 4)
checkfunc(main.subtract, "k", "o")

# Junior got himself a butter brick stress ball.
