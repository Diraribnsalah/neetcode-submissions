class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)
        while left < right :
            mid = left + (right - left)//2
            current_time = 0
            for pile in  piles :
                current_time += math.ceil(pile/mid)
            if current_time > h :
                left = mid + 1
            else :    
                right = mid
        return right
