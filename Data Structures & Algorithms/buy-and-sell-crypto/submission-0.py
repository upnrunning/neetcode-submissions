# profit = 0
# [10,1,5,6,7,1, 300]
# bought = 10
# sold = 10
# 1 = -9, 
# > 0
# 0, -9, -5, -4, -3, -9
# if there's a lower subsequent number, it's definitely better for buying in any case, yopta
# дальше просто двигать вправо пока держимся выше нуля, в обратном случае - бам бам двигаем лево. Потому что пока мы не вышли в -, значит левая граница всегда выгоднее. Дошли до края - берем макс
# [1,1,1,1] - а тут? ну как будто разницы в целом и нет. Есть ли смысл лишние движения делать? Думаю нет, так что инвариант шо profit >=0
# а если будет что-то типа [10, 9, 8, 4, 2] - просто бежим вправо. Но надо не забывать, что профит в день покупки = - prices[i], чтобы эдж кейс на 2 не словить или на [8]. Хотя лучше len == 1 обработать отдельно, чтобы не запутаться
# profit 

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) == 1:
            return 0
        max_profit = 0
        l = 0
        r = 1
        while r < len(prices):
            cur_profit = prices[r] - prices[l]
            if cur_profit >= 0:
                max_profit = max(cur_profit, max_profit)
                r += 1
            else:
                l = r
                r += 1
        return max_profit
