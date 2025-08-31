# WRITE YOUR CLASS HERE
class Rectangle:
    """
    Axis‑aligned rectangle with positive integer sides.
    Rectangles compare by area.
    """
    # ── YOUR CODE ──

    def __init__(self, length = 1, width = 1):
        if type(length) == str or length < 0:
            self.length = 1
        elif type(width) == str or width < 0:
            self.width = 1
        else:
            self.width = width
            self.length = length
    
    def __str__(self):
        return f"Rectangle (w={self.length}, h={self.width})"
    def __repr__(self):
        return f"Rectangle (w={self.length}, h={self.width})"
    def area(self):
        return self.length*self.width
    def perimeter(self):
        return 2*(self.length+self.width)
    def __eq__(self, value):
        return (self.length*self.width) == (value.length*value.width)
    def __lt__(self, value):
        return (self.length*self.width) < (value.length*value.width)
    def __le__(self,value):
        return (self.length*self.width) <= (value.length*value.width)
    def __gt__(self, value):
        return (self.length*self.width) > (value.length*value.width)
    def __ge__(self, value):
        return (self.length*self.width) >= (value.length*value.width)
    def __hash__(self):
        return self.length == self.width


# FREEZE CODE BEGIN
def _visible_tests():
    r1 = Rectangle()            # 1 × 1
    r2 = Rectangle(2, 3)        # area = 6
    r3 = Rectangle(6)           # 6 × 1  area = 6
    r_bad = Rectangle(-5, "x")  # defaults to 1 × 1

    print(r1)                   # Rectangle(w=1, h=1)
    print(r2.area(), r2.perimeter())      # 6 10
    print(r2 == r3)             # True   (equal area)
    print(r1 < r2, r2 <= r3)    # True True
    print(sorted([r2, r1, r3])) # [Rectangle(w=1, h=1), Rectangle(w=2, h=3), Rectangle(w=6, h=1)]

    # hashability check
    d = {r2: "big", r1: "small"}
    print(d[r3])                # big

if __name__ == "__main__":
    _visible_tests()
# FREEZE CODE END
