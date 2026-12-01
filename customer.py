class Member:
    def __init__(self, customer_id, name, city, membership_months, days_since_last_visit, monthly_fee):
        self.customer_id = customer_id
        self.name = name
        self.city = city
        self.membership_months = membership_months
        self.days_since_last_visit = days_since_last_visit
        self.monthly_fee = monthly_fee

member1 = Member("M001", "Sara Lind", "Malmo", 2, 40, 349)
 
print(member1.name)
print(member1.city)
print(member1.membership_months)