# binary triangle
class sol:
    def pattern(self,n):

        for i in range(1,n+1):
            for j in range(i):
                d=i+j
                if d%2==0:
                    print("0",end="")
                else:
                    print("1",end="")
            print()
if __name__=="__main__":
    d=sol()
    n=int(input("Enter number of rows:"))
    d.pattern(n)
