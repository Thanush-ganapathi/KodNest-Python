participant_name=input()
participant_age=int(input())
contribution_amount=float(input())
needs_transportation=input()=="True"
total_fee= contribution_amount + needs_transportation*20

print("Event Registration:")
print(f"Name: {participant_name}")
print(f"Age: {participant_age}")
print(f"Contribution Made: {contribution_amount}")
print(f"Needs Transportation: {needs_transportation}")
print(f"Total: {total_fee}")

