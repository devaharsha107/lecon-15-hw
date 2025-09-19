def calculate_due(total_bill, amount_paid):
    if amount_paid > total_bill:
        return "Overpaid. No due amount."
    due = total_bill - amount_paid
    return f"Due amount: {due}"

# Example usage
total = float(input("Enter total bill amount: "))
paid = float(input("Enter amount paid: "))

result = calculate_due(total, paid)
print(result)
