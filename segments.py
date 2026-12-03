class Segment:
    def __init__(self, name, description):
        self.name = name
        self.description = description
 
    def matches(self, customer):
        raise NotImplementedError("Varje segment måste ha en egen regel")
class SleepingMember(Segment):
    def __init__(self):
        super().__init__(
            "Sovande medlem",
            "Medlem som inte har tränat på minst 30 dagar"
        )
 
    def matches(self, customer):
        return customer.days_since_last_visit >= 30
    
class NewMember(Segment):
    def __init__(self):
        super().__init__(
            "Ny medlem",
            "Medlem som varit medlem i högst 3 månader"
        )
 
    def matches(self, customer):
        return customer.membership_months <= 3

class LoyalMember(Segment):
    def __init__(self):
        super().__init__(
            "Trogen medlem",
            "Medlem som varit medlem i minst 12 månader och besökt gymmet de senaste 14 dagarna"
        )
 
    def matches(self, customer):
        return (
            customer.membership_months >= 12
            and customer.days_since_last_visit <= 14
        )


class OtherMember(Segment):
    def __init__(self):
        super().__init__(
            "Övrig medlem",
            "Medlem som inte passar in i de andra segmenten"
        )
 
    def matches(self, customer):
        return True


def find_segment(customer):
    segments = [
        SleepingMember(),
        NewMember(),
        LoyalMember(),
        OtherMember()
    ]
 
    for segment in segments:
        if segment.matches(customer):
            return segment