class Solution:
    def timeRequiredToBuy(self, tickets: list[int], k: int) -> int:
        count=0
        # for i in range(0,len(tickets)):
        #     if tickets[k]==0:
        #         return count
        #     else:
        #         if tickets[i] >0:
        #             tickets[i]-1
        #             count+=1
        while tickets[k]!=0:
            for i in range(len(tickets)):
                if tickets[i]!=0:
                    tickets[i]-=1
                    count+=1
                if tickets[k]==0:
                    return count
        return count
            
                

        