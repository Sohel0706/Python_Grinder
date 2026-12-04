def decorator(repeat):
	def enclosing(func):
		def inner(*args, **kwargs):
			for i in range(repeat):
				result = func(*args, **kwargs)
			return result
		return inner
	return enclosing

@decorator(3)
def print_statement(*args, **kwargs):
	print(f"Printing function args = {args}, kwargs = {kwargs}")

print_statement(10, 20, a = 15, b = 25)