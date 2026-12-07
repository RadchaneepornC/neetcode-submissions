class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # max area : index_diff * (the min of two height from index diff)
        # brute force: O(nlogn) time complexity from sorting, O(1) extra space 
        # height=[1,7,2,5,4,7,3,6] -- sorted --> [1,2,3,4,5,6,7]
        # this problem challenges: I) the width use the original index making the sort method destroy this II) since the array is not sort, the movement rule is moving to the direction that might find the taller bar to the current shorter bar between two comparable bars
        # since the area comes from the width and height, and the leftmost and rightmost provide the most width and only way to maintain or find the max area is to find the taller bar, but the movement that might find the taller bar is to move the shorter bar since the moving of the higher bar risk to lost the higher more than have chance to find the higher at the cost of decreasing width from moving the index inward
        n = len(heights)
        left,right=0,n-1
        max_area = 0
        while left < right:
            h = min(heights[left], heights[right])
            w = right - left
            area = h*w
            if area > max_area:
                max_area = area
            if heights[left] < heights[right]:
                left+=1
            else:
                right-=1
            
        return max_area