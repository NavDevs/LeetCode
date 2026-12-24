class Solution(object):
    def reverse(self, x):
        s = -1 if x < 0 else 1
        rev = str(abs(x))[::-1]

        limit = "2147483648" if s == -1 else "2147483647"

        if len(rev) > 10 or (len(rev) == 10 and rev > limit):
            return 0

        return int(rev) * s