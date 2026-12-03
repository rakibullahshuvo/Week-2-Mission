
balance = 25000
correct_pin = "1234"
attempt = 0
max_attempt = 3

# Step 1: PIN Verification
while attempt < max_attempt:
    pin = input("Enter your PIN: ")

    if pin == correct_pin:
        print("\nPIN Accepted! Welcome to ATM.")
        break
    else:
        attempt += 1
        remaining = max_attempt - attempt

        if remaining > 0:
            print(f"Wrong PIN! {remaining} attempt(s) remaining.")
        else:
            print("আপনার কার্ড আটকে গেছে 🔒")

if attempt == max_attempt:
    exit()

# Step 2: Money Withdrawal
while True:

    amount = int(input("\nEnter withdrawal amount: "))

    if amount == 0:
        print("Transaction Cancelled.")
        break

    elif amount % 500 != 0:
        print("৳500-এর গুণিতক দিন।")
        continue

    elif amount > 20000:
        print("একবারে সর্বোচ্চ ৳20,000 তুলতে পারবেন।")
        continue

    elif amount > balance:
        print("আপনার অ্যাকাউন্টে পর্যাপ্ত ব্যালেন্স নেই।")
        continue

    # Step 3: Calculate Notes
    else:
        note_1000 = amount // 1000
        remaining_amount = amount % 1000

        note_500 = remaining_amount // 500

        balance -= amount

        # Step 4: Print Receipt
        print("\n========== ATM RECEIPT ==========")
        print(f"Withdraw Amount : ৳{amount:.2f}")
        print("---------------------------------")
        print(f"৳1000 Notes     : {note_1000} pcs")
        print(f"৳500 Notes      : {note_500} pcs")
        print("---------------------------------")
        print(f"Remaining Balance: ৳{balance:.2f}")
        print("=================================")

    # Step 5: Another Transaction
    another = input("\nআরেকটা লেনদেন করবেন? (y/n): ").lower()

    if another == "y":
        continue
    else:
        print("\nThank you for using our ATM!")
        break
