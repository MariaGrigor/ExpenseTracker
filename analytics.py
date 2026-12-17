
def group_operations_by_category(operations):
    """Группировка доходов и расходов по категориям."""

    expenses = {}
    incomes = {}

    for operation in operations:
        category = operation["category"]
        amount = operation["amount"]
        operation_type = operation.get("type", "expense")

        if operation_type == "income":
            incomes[category] = incomes.get(category, 0) + amount
        else:
            expenses[category] = expenses.get(category, 0) + amount

    return expenses, incomes
