original_scores= []

for _ in range(3):
    original_scores.append(int(input()))
alias_score = original_scores
replacement_score = int(input())
additional_score= int(input())

alias_score[0]=replacement_score
alias_score.append(additional_score)
shared_object=original_scores is alias_score
print(original_scores)
print(alias_score)
print(shared_object)
