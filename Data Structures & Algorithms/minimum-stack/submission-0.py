class MinStack:
    def __init__(self):
        # 每個元素儲存元組：(原始數值, 截至此層為止的最小值)
        self.stack: list[tuple[int, int]] = []

    def push(self, value: int) -> None:
        # 若堆疊為空，當前最小值即為 value；否則與前一層的最小值取較小者
        curr_min = value if not self.stack else min(value, self.stack[-1][1])
        self.stack.append((value, curr_min))

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        return self.stack[-1][1]