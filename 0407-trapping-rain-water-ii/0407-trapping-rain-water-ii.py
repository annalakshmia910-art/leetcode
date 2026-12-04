import heapq

class Solution:
    def trapRainWater(self, heightMap):
        if not heightMap or not heightMap[0]:
            return 0

        m = len(heightMap)
        n = len(heightMap[0])

        visited = [[False] * n for _ in range(m)]
        heap = []

        for i in range(m):
            for j in (0, n - 1):
                if not visited[i][j]:
                    visited[i][j] = True
                    heapq.heappush(
                        heap, (heightMap[i][j], i, j)
                    )

        for j in range(n):
            for i in (0, m - 1):
                if not visited[i][j]:
                    visited[i][j] = True
                    heapq.heappush(
                        heap, (heightMap[i][j], i, j)
                    )

        water = 0
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        while heap:
            h, r, c = heapq.heappop(heap)

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if (0 <= nr < m and 0 <= nc < n
                    and not visited[nr][nc]):

                    visited[nr][nc] = True

                    nh = heightMap[nr][nc]

                    if nh < h:
                        water += h - nh

                    heapq.heappush(
                        heap, (max(h, nh), nr, nc)
                    )

        return water