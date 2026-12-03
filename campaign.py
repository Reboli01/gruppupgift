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