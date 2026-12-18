class Solution:
    def destCity(self, paths: list[list[str]]) -> str:
        d={}
        for  i in paths:
            d[i[0]] = [0,0]
        for i in paths:
            if i[1] not in d:
                return i[1]
            d[i[0]][0]+=1
            d[i[1]][1] +=1