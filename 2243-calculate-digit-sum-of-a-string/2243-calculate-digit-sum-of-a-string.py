class Solution:
    def digitSum(self, s, k):
        while len(s) > k:
            result = ""

            for i in range(0, len(s), k):
                total = sum(int(x) for x in s[i:i+k])
                result += str(total)

            s = result

        return s