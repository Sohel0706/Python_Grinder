class DatabaseConnection:
    _instance = None

    def __new__(cls):
        if not cls._instance:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def get_db(self):
        return self._instance
    
obj1 = DatabaseConnection()
obj2 = DatabaseConnection()

print(obj1 is obj2)

print(obj1.get_db())

