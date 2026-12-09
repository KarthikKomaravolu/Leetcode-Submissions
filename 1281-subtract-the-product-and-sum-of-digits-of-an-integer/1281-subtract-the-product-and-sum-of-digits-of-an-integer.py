class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        sum=0
        product=1
        while n>0:
            i=n%10
            sum=sum+i
            product=product*i
            n=n//10
        return product-sum    
        