class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        count = 0 
        window_sum = sum(arr[:k])
        if window_sum // k >= threshold:
            count +=1

        for right in range(k, len(arr)):
            window_sum += arr[right]
            window_sum -= arr[right-k]

            if window_sum // k >= threshold:
                count +=1
        return count
