# Second Largest Element : https://takeuforward.org/plus/dsa/problems/second-largest-element

class Solution:
    def secondLargestElement(self, nums):
    largest = float(-inf) # we can take the value of first index as well
    second_largest = float(-inf) # we can initialize it will -1, it will work only for non negative element
    
    # find the largest element
    
    for i in nums:
        if nums > largest:
            largest = nums
    
    for i in nums:
        if nums > second_largest and nums ! = largest
            second_largest = nums
    
    return -1 
            if second_largest == float(-inf) # if no second largest is found . Ex [5,5,5]
            else second_largest