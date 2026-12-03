import csv
class InvalidMemberDataError(Exception):
    pass
class Member:
    def __init__(self, customer_id, name, city, membership_months, days_since_last_visit, monthly_fee): 
        self.customer_id = customer_id
        self.name = name
        self.city = city
        self.membership_months = membership_months
        self.days_since_last_visit = days_since_last_visit
        self.monthly_fee = monthly_fee
    @property
    def name(self):
        return self._name
 
    @name.setter
    def name(self, value):
        if value.strip() == "":
            raise InvalidMemberDataError("Namnet får inte vara tomt")
        self._name = value  
    @property
    def customer_id(self):
        return self._customer_id
 
    @customer_id.setter
    def customer_id(self, value):
        if value.strip() == "":
            raise InvalidMemberDataError("Medlemsnumret får inte vara tomt")
        self._customer_id = value 

    @property
    def membership_months(self):
        return self._membership_months
 
    @membership_months.setter
    def membership_months(self, value):
        if value < 0:
            raise InvalidMemberDataError("Medlemsmånader får inte vara negativa")
        self._membership_months = value  

    @property
    def days_since_last_visit(self):
        return self._days_since_last_visit
 
    @days_since_last_visit.setter
    def days_since_last_visit(self, value):
        if value < 0:
            raise InvalidMemberDataError("Dagar sedan senaste besöket får inte vara negativa")
        self._days_since_last_visit = value

    @property
    def monthly_fee(self):
        return self._monthly_fee
 
    @monthly_fee.setter
    def monthly_fee(self, value):
        if value <= 0:
            raise InvalidMemberDataError("Månadsavgiften måste vara större än 0")
        self._monthly_fee = value

    def __str__(self):
        return f"{self.customer_id} - {self.name} ({self.city})"
def load_members(filename):
    members = []
 
    with open(filename, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
 
        for row in reader:
            name = row["name"].strip()
 
            if name == "":
                continue
 
            member = Member(
                row["customer_id"].strip(),
                name,
                row["city"].strip(),
                int(row["membership_months"]),
                int(row["days_since_last_visit"]),
                float(row["monthly_fee"])
            )
 
            members.append(member)
 
    return members
 
 
if __name__ == "__main__":

    all_members = load_members("members.csv")
 
    print("Antal medlemmar:", len(all_members))
 
    for member in all_members:

        print(member.name)
 
    test_member = Member("M001", "Sara Lind", "Malmo", 2, 40, 349)

    print(test_member)
 