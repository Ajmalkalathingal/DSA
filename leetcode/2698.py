def punishmentNumber(n):
        """
        :type n: int
        :rtype: int
        """
        res = 0

        def partition(inx , curr, total , string):

            if inx == len(string) and curr == total:
                return True

            for j in range(inx, len(string)+1):
                substring = string[inx:j+1] 
                if substring and partition(j+1, curr + int(substring), total, string):
                    return True

            return False        


        for i in range(1,n+1):
            if partition(0, 0, i , str(i*i)):
                res += i * i
        
        return res

n = 10
print(punishmentNumber(n))

