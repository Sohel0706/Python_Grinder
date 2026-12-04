class HandleZeroDivision:
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, exc_tb):
        if exc_type == ZeroDivisionError:
            print("Zero Division Error occurred")
            return True #Suppresses the error
        return False #Let other errors propagate properly
    
with HandleZeroDivision():
    result = 10 // 0
    print(result)