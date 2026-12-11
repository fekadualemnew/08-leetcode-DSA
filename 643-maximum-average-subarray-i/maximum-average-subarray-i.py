class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        n = len(nums)
        i = 0
        j = k - 1


        current_sum = sum(nums[:k])
        max_sum = current_sum

        while j < n - 1:
            current_sum -= nums[i]
            i += 1
            j += 1
            current_sum += nums[j]
            if current_sum > max_sum:
                max_sum = current_sum

        return max_sum / k


        