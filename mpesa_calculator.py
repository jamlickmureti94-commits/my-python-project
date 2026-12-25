def get_send_fee(amount):
    if amount<= 100:
        return 0
    elif amount <= 500:
        return 7
    elif amount <=1000:
        return 13
    elif amount <=1500:
        return 23
    elif amount <=2500:
        return 33
    elif amount <=5000:
        return 57
    else:
        return 78

print("---M-Pesa Send Money Estimator ---")
amount = float(input("Enter amount to send (KES): "))
fee = get_send_fee(amount)
total = amount + fee

print(f"Amount: KES {fee}")
print(f"Transaction Fee: KES {fee}")
print(f"Total Deducted: KES {total:,.2F}")