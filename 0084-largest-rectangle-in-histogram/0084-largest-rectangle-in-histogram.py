class Solution:
    def largestRectangleArea(self, heights):
        stack = []
        maximum = 0

        for i, h in enumerate(heights):
            start = i

            while stack and stack[-1][1] > h:
                index, height = stack.pop()
                maximum = max(
                    maximum,
                    height * (i - index)
                )
                start = index

            stack.append((start, h))

        for index, height in stack:
            maximum = max(
                maximum,
                height * (len(heights) - index)
            )

        return maximum