class Fraction:
  # parameterized constructor 
  def __init__(self, x, y):
    self.num = x
    self.den = y

  def __str__(self):
    return "{}/{}".format(self.num, self.den)
  
  def __add__(self, other):
    new_num = self.num * other.den + self.den * other.num
    new_den = self.den * other.den 
    return "{}/{}".format(new_num, new_den)
  
  def __sub__(self, other):
    new_num = self.num * other.den - self.den * other.num
    new_den = self.den * other.den 
    return "{}/{}".format(new_num, new_den)
  
  def __mul__(self, other):
    new_num = self.num * other.num
    new_den = self.den * other.den
    return "{}/{}".format(new_num, new_den)

  def __truediv__(self, other):
    new_num = self.num * other.den
    new_den = self.den * other.num
    return "{}/{}".format(new_num, new_den)


# object creation 
object1 = Fraction(3, 4)
object2 = Fraction(1, 2)

# testing
print("Addition:", object1 + object2)
print("Subtraction:", object1 - object2)
print("Multiplication:", object1 * object2)
print("Division:", object1 / object2)
