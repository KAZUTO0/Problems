class Solution:
    def numRescueBoats(self, x: list[int], t: int) -> int:
        l,r = 0,len(x) - 1
        x.sort()
        b=0
        while l<=r:
            if x[l]+x[r] <= t:
                l+=1
            r-=1
            b+=1
        return b

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna