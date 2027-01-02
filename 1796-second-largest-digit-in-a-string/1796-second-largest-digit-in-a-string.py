class Solution:
    def secondHighest(self, s: str) -> int:
        res=set()
        first_max=-1
        second_max=-1
        for i in s:
            if i.isdigit():
                digit=int(i)
                res.add(digit)
                if first_max==float('inf'):
                    first_max=max(first_max,digit)
                    continue
                elif digit>first_max:
                    second_max=first_max
                    first_max=digit
                elif digit>second_max and digit!=first_max:
                    second_max=digit
                else:
                    continue
        return second_max

       
