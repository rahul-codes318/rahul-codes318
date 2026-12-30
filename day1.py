class solution (object):
    def isPowerOfTwo(self,n):
        for i in range (100):
            if n==pow(2,i):
                return True
            return False
n=int(input("enter a number:"))
obj = solution()
ans = obj.isPowerOfTwo(n)
print("result:",ans)
