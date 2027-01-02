class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        
        """
        n=len(nums)
        k=k%n
        def rev(arr,l,r):
            while(l<r):
                arr[l],arr[r]=arr[r],arr[l]
                l+=1
                r-=1
        rev(nums,n-k,n-1)
        rev(nums,0,n-k-1)
        rev(nums,0,n-1)        