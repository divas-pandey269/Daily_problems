class sol:
    def pattern(self,n):
        for i in range(n+1):
            for j in  range(n+1,i,-1):
                print("*",end="")
            print()
if __name__=="__main__":
    d=sol()
    n=int(input("Enter number of rows:"))
    d.pattern(n)
# Enter number of rows: 5
# ******
# *****
# ****
# ***
# **
# *
