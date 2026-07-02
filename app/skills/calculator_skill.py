from app.skills.base_skill import BaseSkill
import ast
import operator
import re


class CalculatorSkill(BaseSkill):

    NAME = "Calculator"

    DESCRIPTION = "Perform mathematical calculations."

    PRIORITY = 10

    ENABLED = True

    TRIGGERS = [

        "احسب",
        "احسبلي",
        "احسب لي",
        "كم يساوي",
        "ناتج",
        "calculate",
        "calc"

    ]

    operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod,
    }

    def can_handle(self, message, brain):

        text = message.lower()

        if any(trigger.lower() in text for trigger in self.TRIGGERS):
            return True

        expr = text.replace(" ", "")

        allowed = "0123456789+-*/().%"

        return expr != "" and all(c in allowed for c in expr)

    def handle(self, message, brain):

        expr = self.extract_expression(message)

        if not expr:
            return "لم أجد عملية حسابية."

        try:

            result = self.eval_expr(expr)

            if isinstance(result, float) and result.is_integer():
                result = int(result)

            return f"النتيجة هي: {result}"

        except Exception:

            return "تعذر حساب العملية."

    def extract_expression(self, text):

        text = text.lower()

        for trigger in self.TRIGGERS:
            text = text.replace(trigger.lower(), "")

        text = text.replace("×", "*")
        text = text.replace("÷", "/")
        text = text.replace("^", "**")

        match = re.findall(r"[0-9+\-*/().%*]+", text)

        if not match:
            return ""

        return "".join(match)

    def eval_expr(self, expr):

        node = ast.parse(expr, mode="eval").body

        return self.eval(node)

    def eval(self, node):

        if isinstance(node, ast.Constant):
            return node.value

        if isinstance(node, ast.BinOp):

            return self.operators[type(node.op)](
                self.eval(node.left),
                self.eval(node.right)
            )

        raise TypeError(node)