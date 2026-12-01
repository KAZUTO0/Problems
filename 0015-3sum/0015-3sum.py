class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        c=0
        nums.sort()
        ans=set()
        for i in range(len(nums)-2):
            j,k=i+1,len(nums)-1
            while j<k:
                if nums[j]+nums[k]==-nums[i]:
                    ans.add((nums[i],nums[j],nums[k]))
                    j+=1
                    k-=1
                elif nums[j]+nums[k]>-nums[i]:
                    k-=1
                else:
                    j+=1
        return list(ans)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna