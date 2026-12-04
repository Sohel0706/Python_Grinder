class CustomContextManager:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None

    def __enter__(self):
            self.file = open(self.filename, self.mode)
            return self.file
        
    def __exit__(self, exc_type, exc_value, exc_traceback):
        if self.file:
            self.file.close()
        else:
            print(f"{exc_value}")

with CustomContextManager('demo.txt', 'w+') as f:
    print(f.write("Writing with the help of context manager."))
print(f.closed)

with CustomContextManager('demo1.txt', 'r+') as f:
    print(f.read())
print(f.closed)