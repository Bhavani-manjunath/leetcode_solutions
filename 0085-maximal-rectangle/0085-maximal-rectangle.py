class Solution(object):
    def maximalRectangle(self, matrix):
        if not matrix:
            return 0

        cols = len(matrix[0])
        heights = [0] * cols
        max_area = 0

        for row in matrix:
            for i in range(cols):
                heights[i] = heights[i] + 1 if row[i] == "1" else 0

            stack = []
            for i, h in enumerate(heights):
                start = i
                while stack and stack[-1][1] > h:
                    index, height = stack.pop()
                    max_area = max(max_area, height * (i - index))
                    start = index
                stack.append((start, h))

            for i, h in stack:
                max_area = max(max_area, h * (cols - i))

        return max_area
