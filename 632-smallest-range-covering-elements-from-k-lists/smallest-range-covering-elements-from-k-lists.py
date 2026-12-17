class Solution:
    def smallestRange(self, nums: list[list[int]]) -> list[int]:
        k = len(nums)
        merged = []

        for list_id in range(k):
            for val in nums[list_id]:
                merged.append((val, list_id))
        merged.sort()
        window_count = {}
        left = 0
        best_range = [float('-inf'), float('inf')]

        for right in range(len(merged)):
            right_val, right_list = merged[right]
            window_count[right_list] = window_count.get(right_list, 0) + 1

            while len(window_count) == k:
                left_val, left_list = merged[left]

                if right_val - left_val < best_range[1] - best_range[0]:
                    best_range = [left_val, right_val]
                
                window_count[left_list] -= 1
                if window_count[left_list] == 0:
                    del window_count[left_list]
                left += 1
        return best_range
                