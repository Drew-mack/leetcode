
# https://leetcode.com/problems/find-all-groups-of-farmland/?envType=daily-question&envId=2026-12-15
class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        groups = []
        rows = len(land)
        columns = len(land[0])

        for i in range(rows):
            for j in range(columns):
                if land[i][j] == 0:
                    continue

                r, c = i, j

                # Find bottom boundary
                while r + 1 < rows and land[r + 1][j] == 1:
                    r += 1

                # Find right boundary
                while c + 1 < columns and land[i][c + 1] == 1:
                    c += 1

                # Record rectangle
                groups.append([i, j, r, c])

                # Mark entire rectangle as visited
                for x in range(i, r + 1):
                    for y in range(j, c + 1):
                        land[x][y] = 0

        return groups