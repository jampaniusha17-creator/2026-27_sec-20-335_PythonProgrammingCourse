# Multiple Inheritance

class Father:
    def father_skill(self):
        print("Father: Knows Driving")


class Mother:
    def mother_skill(self):
        print("Mother: Knows Cooking")


class Child(Father, Mother):
    def child_skill(self):
        print("Child: Knows Programming")


print("Multiple Inheritance:")
c = Child()
c.father_skill()
c.mother_skill()
c.child_skill()


# Multilevel Inheritance

class Grandfather:
    def grandfather_skill(self):
        print("Grandfather: Knows Farming")


class Parent(Grandfather):
    def parent_skill(self):
        print("Parent: Knows Teaching")


class Son(Parent):
    def son_skill(self):
        print("Son: Knows Computer Programming")


print("\nMultilevel Inheritance:")
s = Son()
s.grandfather_skill()
s.parent_skill()
s.son_skill()