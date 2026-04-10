

def calculate_due_amount(total_bill, amount_paid):
    """
    Calculate the remaining due amount after a customer pays part of their bill.
    
    Args:
        total_bill: Total amount of the bill
        amount_paid: Amount paid by the customer
    
    Returns:
        The remaining due amount
    """
    if amount_paid > total_bill:
        return 0
    else:
        due_amount = total_bill - amount_paid
        return due_amount



if __name__ == "__main__":
    try:
        total_bill = float(input("Enter total bill amount: $"))
        amount_paid = float(input("Enter amount paid: $"))
        
        due = calculate_due_amount(total_bill, amount_paid)
        
        if due > 0:
            print(f"\nRemaining due amount: ${due:.2f}")
        else:
            print(f"\nBill paid in full! Change: ${abs(due):.2f}")
    
    except ValueError:
        print("Please enter valid numeric values.")
