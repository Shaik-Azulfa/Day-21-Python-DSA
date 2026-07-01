#Binary Search
def binarySearch(arr, n, k):
    low = 0
    high = n - 1

    while low <= high:
        mid = low + (high - low) // 2

        if arr[mid] == k:
            return mid
        elif arr[mid] < k:
            low = mid + 1
        else:
            high = mid - 1

    return -1

# Driver Code
arr = [1, 2, 3, 4, 5]
n = 5
k = 4
print(binarySearch(arr, n, k)) # 3
#First Repeating Character
class Solution:
    def firstRepeated(self, arr):
        seen = set()
        first_repeating = -1

        for i in range(len(arr)):
            if arr[i] in seen:
                return i + 1 # GFG 1-based index, pehla jo mila wahi return
            else:
                seen.add(arr[i])

        return -1

# arr = [1,5,3,4,3,5,6] → Output: 2
# 3 repeat hua index 4 pe, par 5 pehle repeat hua index 3 pe
# Wait - is logic me 3 pehle milega. GFG me "first occurrence" chahiye
class Solution:
    def firstRepeated(self, arr):
        seen = set()
        first_repeating = -1

        for i in range(len(arr)):
            if arr[i] in seen:
                return i + 1 # GFG 1-based index, pehla jo mila wahi return
            else:
                seen.add(arr[i])

        return -1

# arr = [1,5,3,4,3,5,6] → Output: 2
# 3 repeat hua index 4 pe, par 5 pehle repeat hua index 3 pe
# Wait - is logic me 3 pehle milega. GFG me "first occurrence" chahiye
