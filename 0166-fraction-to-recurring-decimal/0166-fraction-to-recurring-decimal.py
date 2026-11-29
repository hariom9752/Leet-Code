class Solution:
    def fractionToDecimal(self, numerator, denominator):
        if numerator == 0:
            return "0"

        # Sign handle karna
        sign = ""
        if (numerator < 0) != (denominator < 0):
            sign = "-"

        numerator = abs(numerator)
        denominator = abs(denominator)

        # Integer part
        integer_part = numerator // denominator
        remainder = numerator % denominator

        result = sign + str(integer_part)

        if remainder == 0:
            return result

        result += "."

        # Remainder -> position mapping
        seen = {}

        while remainder != 0:

            # Repeating remainder mil gaya
            if remainder in seen:
                index = seen[remainder]
                result = result[:index] + "(" + result[index:] + ")"
                break

            seen[remainder] = len(result)

            remainder *= 10
            digit = remainder // denominator

            result += str(digit)

            remainder %= denominator

        return result