class Solution(object):
    def reverse(self, x):

        sign = -1 if x < 0 else 1
        x = abs(x)
        rev = 0

        limit = 8 if sign == -1 else 7

        while x > 0:
            digit = x % 10 #Reverse the value 
            x = x // 10 

            if rev > 214748364 or (rev == 214748364 and digit > limit): # the value is considered as max limit of 32 bit value and here if it exceeds returns 0
                return 0

            rev = rev * 10 + digit

        return rev * sign # multiply with 1 and reverse  value and -1 if it is less than 0 #took help of ai by solving this question
        