class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x<0:
            return False
        rev=0
        a=x
        while x>0:
            digit =x%10
            rev=rev*10+digit
            x=x//10
        return a==rev  