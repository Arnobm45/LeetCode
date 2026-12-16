
class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:

        all_combinations = []

        def dfs(index, current_combination, current_sum):

            # Target achieved
            if current_sum == target:
                all_combinations.append(current_combination)
                return

            # Stop if candidates are finished or sum exceeds target
            if index >= len(candidates) or current_sum > target:
                return

            # Choice 1: Pick the current candidate
            dfs(
                index,
                current_combination + [candidates[index]],
                current_sum + candidates[index]
            )

            # Choice 2: Skip the current candidate
            dfs(
                index + 1,
                current_combination,
                current_sum
            )

        dfs(0, [], 0)

        return all_combinations