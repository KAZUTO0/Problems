class Solution:
    def minimumAverageDifference(self, l: list[int]) -> int:
        n=len(l)
        p=[0]*n
        p[0]=l[0]
        x=[]
        for i in range(1,n):
            p[i]=p[i-1]+l[i]
        for i in range(1,n):
            x.append(abs((p[i-1]//i)-((p[-1]-p[i-1])//(n-i))))
        x.append(p[-1]//n)
        return x.index(min(x))
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna