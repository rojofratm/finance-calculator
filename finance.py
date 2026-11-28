"""Basic financial mathematics."""
def npv(rate, cashflows):
    if rate <= -1:
        raise ValueError("Rate must exceed -1")
    return sum(c / (1 + rate)**t for t,c in enumerate(cashflows))

def future_value(principal, rate, periods):
    if rate <= -1 or periods < 0:
        raise ValueError("Invalid rate or periods")
    return principal * (1 + rate)**periods

def payment(principal, rate, periods):
    if periods <= 0 or rate <= -1:
        raise ValueError("Invalid rate or periods")
    return principal / periods if rate == 0 else principal * rate / (1 - (1 + rate)**(-periods))
