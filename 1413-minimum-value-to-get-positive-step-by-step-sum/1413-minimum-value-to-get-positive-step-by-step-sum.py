class Solution:
    def minStartValue(self, l: list[int]) -> int:
        n=len(l)
        x=[0]*n
        x[0]=l[0]
        for i in range(1,n):
            x[i]=x[i-1]+l[i]
        if min(x)<1:
            return (1-(min(x)))
        else:
            return 1

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna