class Solution:
    def strongPasswordChecker(self, password):
        n = len(password)

        missing = (
            int(not any(c.islower() for c in password)) +
            int(not any(c.isupper() for c in password)) +
            int(not any(c.isdigit() for c in password))
        )

        replace = 0
        mod0 = 0
        mod1 = 0

        i = 0

        while i < n:
            j = i

            while j < n and password[j] == password[i]:
                j += 1

            length = j - i

            if length >= 3:
                replace += length // 3

                if length % 3 == 0:
                    mod0 += 1
                elif length % 3 == 1:
                    mod1 += 1

            i = j

        if n < 6:
            return max(missing, 6 - n)

        elif n <= 20:
            return max(missing, replace)

        else:
            delete = n - 20

            use = min(delete, mod0)
            replace -= use
            delete -= use

            use = min(delete, mod1 * 2)
            replace -= use // 2
            delete -= use

            replace -= delete // 3

            return (n - 20) + max(missing, replace)