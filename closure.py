def multiply_factor(factor):
	def inner(number):
		return factor * number
	return inner
times_three = multiply_factor(3)
print(times_three(10))
