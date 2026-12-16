skills=[]
for _ in range(5):
     skills.append(input())

skill_record = tuple(skills)
first_three=skill_record[0:3]
last_two= skill_record[-2:]
alternate_skill=skill_record[::2]
reverse_order=skill_record[::-1]

print(skill_record)
print(first_three)
print(last_two)
print(alternate_skill)
print(reverse_order)
