class Vector:
    def __init__ (self, d: int):
        #makes a vector with d dimensions, all starting at zero
        self._coordinates = [0] * d

    def __len__ (self):
        #return how many dimensions this vector has
        return len (self._coordinates)
    
    def __getitem__ (self, j: int):
         #get the value at position j
         return self._coordinates[j]
    
    def __setitem__ (self, j: int, value):
        #change the value at position j
        self._coordinates[j] = value

    def __add__ (self, other: "Vector"):
        #add two vectors of same dimensions and return a new one
        if len (self) != len (other):
            raise ValueError(" Vectors must have the same dimension")
        result = Vector (len(self))
        for j in range (len(self)):
            result[j] = self[j] + other[j]
        return result
    
    def __eq__ (self, other: object):
        #check if two vectors are exactly same
        if not isinstance (other, Vector):
            return NotImplemented
        return self._coordinates == other._coordinates
    
    def __ne__(self, other: object):
        #check if two vectors are different
        return not self == other
    
    def __str__(self):
        #show the vector nicely, e.g. <1, 2, 3>
        return "<" + str(self._coordinates)[1:-1] + ">"