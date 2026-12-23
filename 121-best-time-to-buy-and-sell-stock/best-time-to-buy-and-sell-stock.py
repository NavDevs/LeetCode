class Solution(object):
    def maxProfit(self, prices):
        minProfit  = prices[0]
        maxProfit = 0 

        for i in prices[1:]:

            minProfit =  min(minProfit, i)

            maxProfit = max(maxProfit, i - minProfit)

        return maxProfit 
        
        


                 

        