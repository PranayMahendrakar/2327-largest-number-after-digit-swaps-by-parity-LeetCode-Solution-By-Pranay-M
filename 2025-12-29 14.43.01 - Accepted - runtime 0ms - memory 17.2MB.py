class Solution:
    def largestInteger(self, num: int) -> int:
        s = list(str(num))
        # Separate odd and even digits
        even = sorted([d for d in s if int(d) % 2 == 0], reverse=True)
        odd = sorted([d for d in s if int(d) % 2 == 1], reverse=True)
        
        # Reconstruct the number
        result = []
        ei, oi = 0, 0
        for d in s:
            if int(d) % 2 == 0:
                result.append(even[ei])
                ei += 1
            else:
                result.append(odd[oi])
                oi += 1
        
        return int(''.join(result))