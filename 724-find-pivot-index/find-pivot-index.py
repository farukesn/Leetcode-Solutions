class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        toplam = sum(nums)
        sol_toplam = 0
        
        for i, num in enumerate(nums):
            sag_toplam = toplam - sol_toplam - num
            
            if sol_toplam == sag_toplam:
                return i
            
            sol_toplam += num
            
        return -1