class Solution(object):
    def winningPlayerCount(self, n, pick):
        """
        :type n: int
        :type pick: List[List[int]]
        :rtype: int
        """
        result = 0
        seen = set()
        players = [[0] * 11 for i in range(n)]
        
        for x, y in pick:
            if players[x][y] == x and x not in seen:
                result += 1
                seen.add(x)
            players[x][y] +=1 

        return result