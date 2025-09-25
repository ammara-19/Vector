from Vector import Vector

class App:
        def __init__ (self):
                pass            #no assignment values needed

        def run(self):
                A = Vector (3)
                B = Vector (3)
                C = Vector (4)
                D = Vector (4)
                E = Vector (5)

                print ("The number of dimensions of vector A are:")
                print(len(A), "\n")

        #equality
                print ("Do vectors A", A, "and B", B, "have the same coordinates?")
                print(A==B, "\n")

                print ("Original coordinates of vector C:""\n", C, "\n")

        #setting coordinates of vector C.__setitem__()
                print("Setting cooordinates of dimensions of vector C as 10, 8, 5, 6 respectively")
                C[0] = 2
                C[1] = 4
                C[2] = 6
                C[3] = 8

        # retrun cooridnates of vector C.__getitem__(0)
                print("Displaying new coordinates of Vector C:")
                print(C[0], ",", C[1], ",", C[2], ",", C[3], "\n")

        #checking inequality of vectors C.__ne__(D)
                print("Do vectors C", C, "and D", D, "not have the same coordinates?")
                print (C != D, "\n")

        #testing addition functionality of Vectors
                D[0] = 10
                D[1] = 20
                D[2] = 30
                D[3] = 40

                F = C + D        #C.__add__(D)
                print ("Addition of Vectors C", C, "and D", D, "equals to:")
                print(F, "\n")

        #displaying Vector attributes as String
                print ("Coordinates of Vector E as string:")
                print (E, "\n")     #E.__str__()
