class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left = 0
        right = len(matrix) - 1
        sub_len = len(matrix[0])

        while left <= right:
            med = (left + right)//2
            if target >= matrix[med][0] and target <= matrix[med][sub_len-1]:
                return binary(matrix[med], target)
            elif target > matrix[med][sub_len-1]:
                left = med + 1
            else:
                right = med - 1
        return False


    
def binary(array, target):
    left = 0
    right = len(array) - 1

    while left <= right:
        med = (left+right)//2
        if array[med] == target:
            return True
        elif array[med] > target:
            right = med-1
        else:
            left = med + 1
    return False