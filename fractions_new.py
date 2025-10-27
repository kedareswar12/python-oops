class Fraction:
  # prameterized constructor 
  def __init__(self,x,y):
    self.num = x
    self.den = y

  def __str__(self):
    return "{}/{}".format(self.num,self.den)
  
  def __add__(self,other):
    new_num = self.num*other.den + self.den*other.num
    new_den = self.den*other.den 
    return "{}/{}".format(new_num,new_den)
  
  def __sub__(self,other):
    new_num = self.num*other.den - self.den*other.num
    new_den = self.den*other.den 
    return "{}/{}".format(new_num,new_den)
  
  def __mul__(self,other ):
    pass

  def __truediv__(self,other):



# object creation 
object1= Fraction(3,4)
object1 = Fraction(1,2)
