status_codes = [200, 201, 204, 301, 302, 304, 400, 401, 403, 404, 429, 500, 502, 503, 504]

even_status_codes = list(filter(lambda x: x % 2 == 0, status_codes))
print(even_status_codes)

def return_odd(x):
    if x % 2 != 0:
        return True
    else:
        return False
    
odd_status_codes = list(filter(return_odd, status_codes))
print(odd_status_codes)

# status_codes_string = list(map(lambda x: str(x), status_codes)) # not required
status_codes_string = list(map(str, status_codes))
print(status_codes_string)