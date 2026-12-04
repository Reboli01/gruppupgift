from customer import load_members
from campaign import Campaign
 
 
def main():
    members = load_members("members.csv")
 
    campaign = Campaign()
    campaign.add_members(members)
 
    print("Antal inlästa medlemmar:", len(members))
    print()
    print("Antal medlemmar per segment:")
 
    campaign.count_members_per_segment()
    campaign.print_members_per_segment()
    campaign.write_campaign_list("Sovande medlem", "kampanjlista.csv")
 
if __name__ == "__main__":
    main()
