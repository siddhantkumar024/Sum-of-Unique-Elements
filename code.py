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
