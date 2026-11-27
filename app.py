from main import calculate_trust_score

print("=== TrustPass AI - Check Your Trust Score ===")
print("For Spaza Shops, Vendors & Small Businesses in SA\n")

try:
    name = input("Business name: ")
    income = float(input("Monthly income (R): "))
    on_time = int(input("How many payments did you pay ON TIME? "))
    total = int(input("How many payments TOTAL? "))
    months = int(input("How many months have you been running? "))
    btype = input("Business type (spaza / salon / vendor / stokvel): ")

    score, risk, exp, steps = calculate_trust_score(income, on_time, total, months, btype)

    print("\n" + "="*50)
    print(f"🏪 {name} - Trust Score: {score}/100")
    print(f"⚠️  {risk}")
    print(f"\n💡 {exp}")
    print("\n📈 How to improve:")
    for i, s in enumerate(steps, 1):
        print(f"  {i}. {s}")
    print("="*50)

except ValueError:
    print("❌ Please enter numbers only for income / payments / months. Try again.")