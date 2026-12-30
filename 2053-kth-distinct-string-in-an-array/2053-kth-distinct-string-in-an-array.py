class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        dist_arr=[]
        for i in range(len(arr)):
            if arr.count(arr[i])==1:
                dist_arr.append(arr[i]) 
        
        if len(dist_arr)<k:
            return ""
        else: return dist_arr[k-1] 

        