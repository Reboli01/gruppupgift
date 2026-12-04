import csv
from segments import SleepingMember, NewMember, LoyalMember, OtherMember
 
 
class Campaign:
 
    def __init__(self):

        self.segments = [

            SleepingMember(),

            NewMember(),

            LoyalMember(),

            OtherMember()

        ]
 
        self.members = []
 
        for segment in self.segments:

            segment.members = []
 
 
    def add_member(self, member):

        self.members.append(member)
 
        for segment in self.segments:

            if segment.matches(member):

                segment.members.append(member)

                return segment
 
 
    def add_members(self, members):

        for member in members:

            self.add_member(member)
 
 
    def get_members_in_segment(self, segment_name):

        for segment in self.segments:

            if segment.name == segment_name:

                return segment.members
 
        return []
 
 
    def count_members_per_segment(self):

        for segment in self.segments:

            print(f"{segment.name}: {len(segment.members)}")
 
 
    def print_members_per_segment(self):

        for segment in self.segments:

            print()

            print(segment.name + ":")
 
            for member in segment.members:

                print("-", member.name)

    def write_campaign_list(self, segment_name, filename):

        members = self.get_members_in_segment(segment_name)
 
        if not any(segment.name == segment_name for segment in self.segments):

            print("Segmentet finns inte.")

            return False
 
        try:

            with open(filename, "w", encoding="utf-8", newline="") as file:

                writer = csv.DictWriter(

                    file,

                    fieldnames=[

                        "customer_id",

                        "name",

                        "city",

                        "days_since_last_visit"

                    ]

                )
 
                writer.writeheader()
 
                for member in members:

                    writer.writerow({

                        "customer_id": member.customer_id,

                        "name": member.name,

                        "city": member.city,

                        "days_since_last_visit": member.days_since_last_visit

                    })
 
            print(f"Kampanjlistan har sparats i {filename}.")

            return True
 
        except OSError as error:

            print(f"Kunde inte skriva filen: {error}")

            return False
 