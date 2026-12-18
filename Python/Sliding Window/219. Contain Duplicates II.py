'''
Question Link: https://leetcode.com/problems/contains-duplicate-ii/

Given an integer array nums and an integer k, return true if there are two distinct indices i and j in the array such that nums[i] == nums[j] and abs(i - j) <= k.


Example 1:
Input: nums = [1,2,3,1], k = 3
Output: true

Example 2:
Input: nums = [1,0,1,1], k = 1
Output: true

Example 3:
Input: nums = [1,2,3,1,2,3], k = 2
Output: false
 

Constraints:
1 <= nums.length <= 105
-109 <= nums[i] <= 109
0 <= k <= 105
 

'''


# Solution1: Sliding window

from ast import List
class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:

    # BRUTE fORCE
        # for Left in range(len(nums)):
        #     for Right in range(Left + 1, min(len(nums), Left + k + 1)):
        #         if nums[Left] == nums[Right]:
        #             return True
        # return False

    # HASH MAP
        # mp = {}

        # for i in range(len(nums)):
        #     if nums[i] in mp and i - mp[nums[i]] <= k:
        #         return True
        #     mp[nums[i]] = i

        # return False


    # # HASH SET
    #     window = set()
    #     L = 0

    #     for R in range(len(nums)):
    #         if R - L > k:
    #             window.remove(nums[L])
    #             L += 1
    #         if nums[R] in window:
    #             return True
    #         window.add(nums[R])

    #     return False


    # from typing import List

        seen = set()
        for i in range(len(nums)):
            if nums[i] in seen:
                return True
            seen.add(nums[i])
            if len(seen) > k:
                seen.remove(nums[i - k])
        return False
    

        

