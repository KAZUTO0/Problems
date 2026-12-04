class Solution:
    def runningSum(self, a: list[int]) -> list[int]:
        n=len(a)
        p=[0]*n
        p[0]=a[0]
        for i in range(1,n):
            p[i]=p[i-1]+a[i]
        return p

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna