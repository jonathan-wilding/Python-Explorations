memberships = []
membership_count = 0
while True:
    membership_name = input("What is the members name? ").title()
    membership_bday = input("What is the members birthday? (mm/dd/yy) ")
    membership_record_number = input("What is the members membership record number? ")
    memberships.append([membership_name, membership_bday, membership_record_number])
    membership_count += 1
    if membership_count == 3:
        break
for record in memberships:
    print(record[0])
    print(record[1])
    print(record[2])
    print()