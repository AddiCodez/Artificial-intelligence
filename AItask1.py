# def basic_rule_based_system(input_value):
#     if input_value < 10:
#         return "Low"
#     else:
#         return "High"
#
# result = basic_rule_based_system(7)
# print(result)  # Output: Low

# week_03/tax_rule_engine.py

class TaxRuleEngine:
    def __init__(self, rules):
        self.rules = rules

    def calculate_tax(self, income):
        tax = 0
        for rule in self.rules:
            tax += rule(income)
        return tax


if __name__ == "__main__":

    rules = [
        lambda income: 0 if income <= 12570 else 0,
        lambda income: max(0, min(income, 50270) - 12570) * 0.20,
        lambda income: max(0, min(income, 125140) - 50270) * 0.40,
        lambda income: max(0, income - 125140) * 0.45,
    ]

    engine = TaxRuleEngine(rules)

    test_incomes = [10000, 20000, 60000, 130000, 200000]
    for income in test_incomes:
        print(f"Income: £{income}, Tax: £{engine.calculate_tax(income):.2f}")

