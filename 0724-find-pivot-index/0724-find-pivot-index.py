class Solution:
    def pivotIndex(self, a: list[int]) -> int:
        n=len(a)
        p=[0]*(n+1)
        p[0]=a[0]
        for i in range(1,n):
            p[i]=p[i-1]+a[i]
        for i in range(len(p)-1):
            if p[i-1]==(p[-2]-p[i]):
                return i
        return -1

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna