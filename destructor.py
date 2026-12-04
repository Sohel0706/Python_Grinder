class BluePrint:

    object_count = 0

    def __init__(self, name):
        self.name = name
        print(f"Object created with name : {self.name}")
        BluePrint.object_count += 1
        print(f"Number of objects created : {self.object_count}")

    def __del__(self):
        print(f"Destructor called for instance with name : {self.name}")

    def print_obj(self):
        print(f"Object print_obj called with name : {self.name}")


obj1 = BluePrint("Instance1")
obj1.print_obj()
del obj1

obj2 = BluePrint("Instance2")


