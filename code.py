class Solution:
    def sumOfUnique(self, nums: List[int]) -> int:
        d={}
        for num in nums:
            if num not in d:
                d[num]=1
            else:
                d[num]+=1
        s=0
        for k,v in d.items():
            if v==1:
                s+=k
        return s
#--------------------------------------------------------------------------------------------------------------------- 
#solution 2
class Solution:
    def sumOfUnique(self, nums: List[int]) -> int:
        nums.sort()
        n=len(nums)
        d=nums[0]
        c=1
        s=0
        for i in range(1,n+1):
            if i<n and nums[i-1]==nums[i]:
                c+=1
            else:
                if c==1:
                    print(nums[i-1])
                    s+=nums[i-1]
                c=1
        return s


        
