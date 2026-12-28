class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        left = 0
        window_sum = 0
        best = 0
        freq = {}
        for right, value in enumerate(nums):
            window_sum += value
            freq[value] = freq.get(value, 0) + 1
            if right - left + 1 > k:
                outgoing = nums[left]
                window_sum -= outgoing
                freq[outgoing] -= 1
                if freq[outgoing] == 0:
                    del freq[outgoing]
                left += 1
            if right - left + 1 == k and len(freq) == k:
                best = max(best, window_sum)
        return best
