'''

47. Permutations II

Question Link : https://leetcode.com/problems/permutations-ii/description/?envType=problem-list-v2&envId=sorting


Given a collection of numbers, nums, that might contain duplicates, return all possible unique permutations in any order.

 

Example 1:

Input: nums = [1,1,2]
Output:
[[1,1,2],
 [1,2,1],
 [2,1,1]]
Example 2:

Input: nums = [1,2,3]
Output: [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]
 

Constraints:

1 <= nums.length <= 8
-10 <= nums[i] <= 10
 



'''


class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        self.backtrack(nums, [], res)
        return res


    def backtrack(self, nums, path, res):
        if not nums:
            res.append(path)
            return

        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            self.backtrack(nums[:i] + nums[i + 1:], path + [nums[i]], res)



## Better performance

class Solution:
    def backtrack(self,i,nums,res):
        if i==len(nums) and (nums not in res):
            res.append(nums[:])
            return
        for j in range(i,len(nums)):
            nums[i],nums[j]=nums[j],nums[i]
            self.backtrack(i+1,nums,res)
            nums[i],nums[j]=nums[j],nums[i]

    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res=[]
        self.backtrack(0,nums, res)
        return res
        

# Alternative approach using itertools:



class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        from itertools import permutations
        return list(set(permutations(nums)))

# Alternative approach using DFS and a counter to handle duplicates:

class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        from collections import Counter
        res = []
        counter = Counter(nums)
        self.dfs(counter, [], res, len(nums))
        return res

    def dfs(self, counter, path, res, length):
        if len(path) == length:
            res.append(path)
            return
        for num in counter:
            if counter[num] > 0:
                counter[num] -= 1
                self.dfs(counter, path + [num], res, length)
                counter[num] += 1