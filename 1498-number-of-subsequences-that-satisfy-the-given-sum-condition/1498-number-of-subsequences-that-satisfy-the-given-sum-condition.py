class Solution:
    def numSubseq(self, a: list[int], t: int) -> int:
        n=len(a)
        i=0 
        j=n-1
        a.sort()
        ans=0
        while i<=j:
            if a[i]+a[j]<=t:
                ans+=2**(j-i)
                i+=1
            else:
                j-=1
        return ans%((10**9)+7)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna