# class parent:
#     def prime(self):
#         print("parent prime method")
# class child(parent):
#     def prime(self):
#         print("child prime method")

# child_obj=child()
# child_obj.prime()

#Single levevl Inheritance....
class parent:
    cls_name="parent"
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def add(self):
        return self.a+self.b
    def sub(self):
        return self.a-self.b
class child(parent):
    cls1_name="child"
    def __init__(self,a,b):
        self.a=a
        self.b=b
child_obj=child(5,1)
p_obj=parent(9,1)
print(child_obj.add())
print(p_obj.add())
print(child_obj.cls_name)