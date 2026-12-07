class Solution(object):
    def isUgly(self, n):
        
        # Ugly numbers must be positive integers
        if n <= 0:
            return False
        
        # Divide by 2, 3, and 5 as much as possible
        for p in [2, 3, 5]:
            while n % p == 0:
                n //= p
                
        # If we reached 1, it only had 2, 3, and 5 as prime factors
        return n == 1