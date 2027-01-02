
class Solution:
    def secondHighest(self, s: str) -> int:
        digits = []

        for ch in s:
            if ch.isdigit():
                if int(ch) not in digits:
                    digits.append(int(ch))

        digits.sort(reverse=True)

        if len(digits) < 2:
            return -1

        return digits[1]
