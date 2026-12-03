from decimal import Decimal

# Personalized from ID number 8617274: D1 = 4 (last digit), D2 = 7 (second to last)
D1 = 4
D2 = 7

ALERT_THRESHOLD_PERCENT = 70 + D1  # 74 %
MAX_EXPENSE_AMOUNT = Decimal((D2 + 1) * 100)  # 800 Bs
