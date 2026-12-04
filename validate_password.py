import re

def validate_password(inp):
    pattern = r"^(?=.*[A-Z])(?=.*\d).{8,}$"
    return bool(re.match(pattern, inp))
    
    
inp = "Hello@"
inp1 = "ABCDE"
inp2 = "123456"
inp3 = "Sohel@134"
print(inp, validate_password(inp))
print(inp1, validate_password(inp1))
print(inp2, validate_password(inp2))
print(inp3, validate_password(inp3))