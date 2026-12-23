class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        d={}
        j=0
        a=0
        for i in range(len(fruits)):
            if fruits[i] not in d:
                d[fruits[i]]=0
            d[fruits[i]]+=1
            while len(d)>2:
                d[fruits[j]]-=1
                if d[fruits[j]]==0:
                    del d[fruits[j]]
                j+=1
        for key,values in d.items():
            a+=values
        return a