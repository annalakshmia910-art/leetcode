class Solution:
    def minimumPairRemoval(self, nums):
        nums = nums[:]
        count = 0

        while any(nums[i] > nums[i + 1]
                  for i in range(len(nums) - 1)):

            idx = min(
                range(len(nums) - 1),
                key=lambda i: nums[i] + nums[i + 1]
            )

            nums[idx] += nums[idx + 1]
            nums.pop(idx + 1)
            count += 1

        return count