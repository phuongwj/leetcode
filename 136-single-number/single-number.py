class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        storage = {}

        for i in range(len(nums)):
            if nums[i] not in storage:
                storage[nums[i]] = 1
            else:
                storage[nums[i]] += 1

        single = 0
        for key, value in storage.items():
            if value == 1:
                single = key

        return single