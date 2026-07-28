class Student:
    def __init__(self, n, s):
        self.name = n
        self.score = s

    @property
    def score(self):
        return self.__s

    @score.setter
    def score(self, a):
        if 0 <= a <= 100:
            self.__s = a
        else:
            print("Invalid Score")
            self.__s = 0


n = input("Enter Student Name: ")
s = int(input("Enter Score: "))

x = Student(n, s)

print("Name =", x.name)
print("Score =", x.score)

a = int(input("Enter New Score: "))
x.score = a

print("Updated Score =", x.score)