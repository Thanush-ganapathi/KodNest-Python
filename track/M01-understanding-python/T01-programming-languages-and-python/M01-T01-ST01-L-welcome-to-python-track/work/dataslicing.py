word=input()

first=int(input())
second=int(input())
third=int(input())

numbers=[first ,second ,third]
record=(first, second , third)

slice_word = word[1:-1]
slice_numbers = numbers[0:3]
slice_record = record[::-1]

print(slice_word)
print(slice_numbers)
print(slice_record)
