class Solution:
    def numRescueBoats(self, x: list[int], t: int) -> int:
        l,r = 0,len(x) - 1
        x.sort()
        res = []
        while l<r:
            if x[l]+x[r] <= t:
                res.append([x[l], x[r]])
                l+=1
                r-=1
            else:
                r-=1
        return len(x)-len(res)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna