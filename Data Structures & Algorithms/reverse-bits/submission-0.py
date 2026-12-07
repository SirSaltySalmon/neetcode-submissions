class Solution:
    def reverseBits(self, n: int) -> int:
        res = 0
        for i in range(31,-1,-1):
            cur_bit = n % 2
            res += cur_bit * (2 ** i)
            n = n // 2
        
        return res