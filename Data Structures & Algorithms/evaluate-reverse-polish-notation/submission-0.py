from typing import List

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        """
        核心思路 (Stack 堆疊線性求值)：
        逆波蘭表示法（後序表達式）已由位置決定運算優先級，不需括號。
        由左至右掃描 tokens：遇到數字就推入 Stack，遇到運算子就彈出頂端兩個數字運算，
        並將結果推回 Stack，直到所有 token 處理完畢。
        """
        token_stack = []

        for token in tokens:
            # 1. 遇到四則運算子：依序彈出「右運算元」與「左運算元」進行計算
            if token in {'+', '-', '*', '/'}:
                # 注意 LIFO 順序：先 pop 出來的是右運算元 (op2)，後 pop 出來的是左運算元 (op1)
                op2 = token_stack.pop()
                op1 = token_stack.pop()

                if token == '+':
                    result = op1 + op2
                elif token == '-':
                    result = op1 - op2
                elif token == '*':
                    result = op1 * op2
                else:
                    # 關鍵陷阱：題目要求整數除法「向零截斷」(truncate toward zero)
                    # Python 的 // 是向下取整（如 -7 // 2 = -4），必須改用 int(op1 / op2) 才會得到 -3
                    result = int(op1 / op2)

                # 將計算結果推回 Stack，供後續運算使用
                token_stack.append(result)

            # 2. 遇到數字字串（包含負數如 "-11"）：轉為整數後推入 Stack
            else:
                token_stack.append(int(token))

        # 合法的 RPN 表達式在掃描結束後，Stack 中只會剩下唯一一個最終結果
        return token_stack[0]