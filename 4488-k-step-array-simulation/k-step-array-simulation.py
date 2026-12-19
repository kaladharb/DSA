class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        n=len(nums)
        res=[0]*n
        while(k!=0):
            for i in range(n):
                if i>0 and nums[i]>nums[i-1]:
                    res[i]=nums[i]+1
                else:
                    res[i]=nums[i]

                if i<n-1 and nums[i]<=nums[i+1]:
                    res[i]=res[i]-1

            nums=res[:]
            k-=1
        return nums


        



                


                
            
            
        
            