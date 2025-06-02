import math

class Vec2:
    def __init__(self, x=0.0, y=0.0):
        self.x = x
        self.y = y

    def __str__(self):
        return "{"+str(self.x)+","+str(self.y)+"}"

    def __add__(self, other):
        if isinstance(other, Vec2):
            return Vec2(self.x + other.x, self.y + other.y)
        raise TypeError("Operand must be an instance of Vector2")

    def __sub__(self, other):
        if isinstance(other, Vec2):
            return Vec2(self.x - other.x, self.y - other.y)
        raise TypeError("Operand must be an instance of Vector2")
    
    def __eq__(self,other):
        if isinstance(other, Vec2):
            return math.isclose(self.x, other.x) and math.isclose(self.y, other.y)
    
    def __truediv__(self, scalar):
        if isinstance(scalar, (int, float)) and scalar != 0:
            return Vec2(self.x / scalar, self.y / scalar)
        elif isinstance(scalar,Vec2) and scalar.x!=0 and scalar.y!=0:
            return Vec2(self.x / scalar.x, self.y / scalar.y)
        raise ValueError("Operand must be a non-zero number")
    
    def __hash__(self) -> int:
        return hash((self.x,self.y))
    
    def __repr__(self):
        return str(self)
    
    def __mod__(self,other):
        if isinstance(other, Vec2):
            return Vec2(self.x%other.x,self.y%other.y)
        elif isinstance(other,float):
            return Vec2(self.x%other,self.y%other)
        
    def __mul__(self,other):
        if isinstance(other,float) or isinstance(other,int):
            return Vec2(self.x*other,self.y*other)