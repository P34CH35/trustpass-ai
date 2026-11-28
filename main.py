# TrustPass AI - Explainable Trust Score for Small Businesses
# Built for SLAY HACKS 2026 by Liyema Kula

def calculate_trust_score(monthly_income, on_time_payments, total_payments, months_in_business, business_type):
    """
    Returns: score (0-100), risk_level, explanation, improvements
    Fair by design: payment behaviour matters more than history length
    """
    # 1. Payment Reliability - 50 points (most important)
    if total_payments == 0:
        payment_rate = 0
    else:
        payment_rate = on_time_payments / total_payments
    
    payment_score = payment_rate * 50

    # 2. Business Stability - 25 points
    if months_in_business >= 24:
        stability_score = 25
    elif months_in_business >= 12:
        stability_score = 20
    elif months_in_business >= 6:
        stability_score = 15
    elif months_in_business >= 3:
        stability_score = 10
    else:
        stability_score = 5

    # 3. Income Consistency - 15 points
    if monthly_income >= 15000:
        income_score = 15
    elif monthly_income >= 8000:
        income_score = 12
    elif monthly_income >= 4000:
        income_score = 9
    elif monthly_income >= 2000:
        income_score = 6
    else:
        income_score = 3

    # 4. Business Type Bonus - 10 points
    trusted_types = ["spaza", "grocery", "salon", "tuckshop", "stokvel"]
    if business_type.lower() in trusted_types:
        type_score = 10
    else:
        type_score = 7

    total = payment_score + stability_score + income_score + type_score
    score = int(min(100, max(0, total)))

    # Risk Level
    if score >= 80:
        risk = "LOW RISK - Excellent"
    elif score >= 65:
        risk = "MEDIUM-LOW RISK - Good"
    elif score >= 50:
        risk = "MEDIUM RISK - Fair"
    elif score >= 35:
        risk = "HIGH RISK - Needs Work"
    else:
        risk = "VERY HIGH RISK - Building Trust"

    # Explainable AI - Plain English
    explanation = f"Your score is {score}/100. "
    explanation += f"You paid {on_time_payments} out of {total_payments} payments on time ({int(payment_rate*100)}%). "
    explanation += f"You have been running for {months_in_business} months with R{monthly_income} monthly income. "

    if payment_rate >= 0.9:
        explanation += "Your on-time payments are very strong - this is why your score is high. "
    elif payment_rate >= 0.7:
        explanation += "Your payments are good, but a few late payments are holding you back. "
    else:
        explanation += "Late payments are the main reason your score is low. Fixing this will raise it fastest. "

    if months_in_business < 6:
        explanation += "Your short business history is also holding you back, but this will improve with time."

    # 3 Steps to Improve
    improvements = []
    if payment_rate < 1.0:
        improvements.append(f"Pay your next 3 payments on time - this alone could add +{int((1-payment_rate)*30)} points")
    if months_in_business < 12:
        improvements.append("Keep your business running 6 more months - stability adds up to +10 points")
    if monthly_income < 8000:
        improvements.append("Record all cash income - many spaza owners under-report income, which lowers their score")
    
    if not improvements:
        improvements = ["Keep it up! Maintain 100% on-time payments", "Consider applying for a small stock credit to build more history", "Share your TrustPass score with suppliers to negotiate better terms"]

    return score, risk, explanation, improvements[:3]

# --- DEMO / CLI ---
if __name__ == "__main__":
    print("=== TrustPass AI ===")
    print("Example: Spaza shop in Ugie\n")

    # Test 1 - Good business
    score, risk, exp, steps = calculate_trust_score(
        monthly_income=9000,
        on_time_payments=11,
        total_payments=12,
        months_in_business=14,
        business_type="spaza"
    )
    print(f"Score: {score}/100 - Lee Spaza")
    print(f"Risk: {risk}")
    print(f"Explanation: {exp}")
    print("How to improve:")
    for i, s in enumerate(steps, 1):
        print(f"  {i}. {s}")

    print("\n---\n")

    # Test 2 - New business
    score2, risk2, exp2, steps2 = calculate_trust_score(3500, 2, 3, 2, "vendor")
    print(f"Score: {score2}/100 - Unknown Spaza Shop")
    print(f"Risk: {risk2}")
    print(f"Explanation: {exp2}")
    for i, s in enumerate(steps2, 1):
        print(f"  {i}. {s}")

        print("\n---\n")

    # Test 3 - Medium business - Mama's Kitchen
    score3, risk3, exp3, steps3 = calculate_trust_score(4500, 6, 10, 7, "spaza")
    print(f"Score: {score3}/100 - Mama's Kitchen")
    print(f"Risk: {risk3}")
    print(f"Explanation: {exp3}")
    for i, s in enumerate(steps3, 1):
        print(f"  {i}. {s}")

    print("\n---\n")

    # Test 4 - Low business - Thabo's Corner
    score4, risk4, exp4, steps4 = calculate_trust_score(1800, 3, 8, 4, "tuckshop")
    print(f"Score: {score4}/100 - Thabo's Corner")
    print(f"Risk: {risk4}")
    print(f"Explanation: {exp4}")
    for i, s in enumerate(steps4, 1):
        print(f"  {i}. {s}")
    
