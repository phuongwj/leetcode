class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        current = set(nums)
        result = []

        for i in range(1, len(nums) + 1):
            if i not in current:
                result.append(i)

        return result