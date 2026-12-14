class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        answer = [[],[]]
        set1 = set(nums1)
        set2 = set(nums2)
        for num1 in set1:
            if num1 not in set2:
                answer[0].append(num1)
        for num2 in set2:
            if num2 not in set1:
                answer[1].append(num2)       
        return answer