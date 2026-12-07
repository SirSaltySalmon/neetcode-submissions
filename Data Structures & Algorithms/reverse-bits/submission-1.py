class Solution:
    def reverseBits(self, n: int) -> int:
        res = 0
        for i in range(32):
            bit = (n >> i) & 1  # Extract i-th bit from right
            res += (bit << (31 - i))  # Place it at (31-i)-th position
        return res