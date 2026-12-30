from collections import deque
from typing import List


class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        output = []
        dq = deque()  # stores indices; values in nums[idx] stay strictly decreasing

        for right, val in enumerate(nums):
            # 1. Remove older elements from the back that are <= current value
            while dq and nums[dq[-1]] <= val:
                dq.pop()
            dq.append(right)

            # 2. Evict the front if its index has fallen out of the current window
            left = right - k + 1
            if dq[0] < left:
                dq.popleft()

            # 3. Once the first full window is formed, record the max (front of deque)
            if left >= 0:
                output.append(nums[dq[0]])

        return output