
def validate_transaction(amount, category, description):
    if amount <= 0:
        return False, "Amount must be greater than zero."

    if not category.strip():
        return False, "Category cannot be empty."

    if not description.strip():
        return False, "Description cannot be empty."

    return True, "Transaction validated successfully."
