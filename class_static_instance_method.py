class Myclass:
    objects_created = 0

    def instance_method(self):
        print("Instance method called", self)
        Myclass.objects_created += 1
    @classmethod
    def class_method(cls):
        print("Class method called", cls)
        print(f"Objects created : {cls.objects_created}")

    @staticmethod
    def static_method():
        print("Static method called")

obj = Myclass()
obj.instance_method()
obj.class_method()
obj.static_method()

Myclass.class_method()
Myclass.static_method()
#Myclass.instance_method() gives error

