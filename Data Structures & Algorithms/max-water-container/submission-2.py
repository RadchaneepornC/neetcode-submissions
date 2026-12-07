class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # max area : index_diff * (the min of two height from index diff)
        # brute force: O(n^2) time complexity, O(1) extra space 
        # below is two pointer method: O(n) time complexity, O(1) extra space
        # this problem challenges: I) the width use the original index making the sort method destroy this and sorting the array did not help to slove the problem
        # The area is width * height, where height = the shorter of the two bars. We start with the leftmost and rightmost bars because they give the maximum width, and every move inward shrinks the width, so the only chance to find a bigger area is to find a taller bar (it is necessary, but not a guarantee). Moving the taller bar can never help: the height stays
        # capped by the shorter bar while the width shrinks, so the area can only stay the same or get smaller. Therefore we always move the shorter bar. This is safe because moving it skips every remaining pair that uses that shorter bar, and all of those pairs have a smaller width and a height capped by that same bar, so none of them can beat the area we just recorded.
        n = len(heights)
        left, right=0, n-1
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