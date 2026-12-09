class Solution:
    def subarraysDivByK(self, l: list[int], k: int) -> int:
        c=0
        sm=0
        d={0:1}
        for i in l:
            sm+=i
            r=sm%k
            if r in d:
                c+=d.get(r,0)
            d[r]=d.get(r, 0)+1
        return c

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna