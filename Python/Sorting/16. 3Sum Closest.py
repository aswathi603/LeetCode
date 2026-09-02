'''

16. 3Sum Closest

Question Link: https://leetcode.com/problems/3sum-closest/description/?envType=problem-list-v2&envId=sorting

Given an integer array nums of length n and an integer target, find three integers at distinct indices in nums such that the sum is closest to target.

Return the sum of the three integers.

You may assume that each input would have exactly one solution.

 

Example 1:

Input: nums = [-1,2,1,-4], target = 1
Output: 2
Explanation: The sum that is closest to the target is 2. (-1 + 2 + 1 = 2).
Example 2:

Input: nums = [0,0,0], target = 1
Output: 0
Explanation: The sum that is closest to the target is 0. (0 + 0 + 0 = 0).
 

Constraints:

3 <= nums.length <= 500
-1000 <= nums[i] <= 1000
-104 <= target <= 104

'''

class Soltuion:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        n = len(nums)

        nums.sort()

        res = float('inf')

        for i in range( n - 2):
            left = i + 1
            right = n - 1

            while right > left:

                currTotal = nums[i] + nums[left] + nums[right]

                if abs(currTotal - target) < abs(res - target):
                    res = currTotal

                elif currTotal > target:
                    left+=1

                elif currTotal < target:
                    right -= 1

                else:
                    return currTotal
        return res
    

