class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:

        import math

        def lcm(x, y):
            return (x // math.gcd(x, y)) * y

        ab = lcm(a, b)
        ac = lcm(a, c)
        bc = lcm(b, c)
        abc = lcm(ab, c)

        low = 1
        high = 2000000000

        while low < high:
            mid = low + (high - low) // 2

            count = (mid // a + mid // b + mid // c
                     - mid // ab - mid // ac - mid // bc
                     + mid // abc)

            if count >= n:
                high = mid
            else:
                low = mid + 1

        return low