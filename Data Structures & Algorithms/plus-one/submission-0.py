class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        digits[-1] += 1
        if digits[-1] < 10:
            return digits
        
        carry = 1
        digits[-1] -= 10
        index = len(digits) - 2
        while carry > 0 and index >= 0:
            digits[index] = digits[index] + carry
            if digits[index] < 10:
                carry = 0
            else:
                digits[index] -= 10
            index -= 1
        
        if carry > 0:
            digits.insert(0, 1)
        
        return digits