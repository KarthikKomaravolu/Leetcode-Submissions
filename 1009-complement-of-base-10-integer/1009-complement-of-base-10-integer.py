class Solution:
    def bitwiseComplement(self, n: int) -> int:
        b=bin(n)[2:]
        return (2**len(b))-n-1
        