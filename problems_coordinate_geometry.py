# · A user can create and view 2D coordinates
# . A user can find out the distance between 2 coordinates
# · A user can find find the distance of a coordinate from origin
# · A user can check if a point lies on a given line
# · A user can find the distance between a given 2D point and a given line


class Point:
  def __init__(self,x,y):
    self.xco = x
    self.yco = y

  def __str__(self):
    return '<{},{}>'.format(self.xcod,self.ycod)
  

  def euclidian_distance(self):

p1 = Point(0,0)
p2 = Point(-2,-1)

print(p2)