from collections import Counter

with open ("Day1.txt","r") as file:
    numbers = file.read().split()

    number_counts = Counter(numbers)

for number, count in number_counts.items():
    print(f"{number}: {count}")

most_repeated_number = number_counts.most_common(1)[0][0]
print(f"The most repeated number is: {most_repeated_number}")

second_most_repeated_number = number_counts.most_common(2)[1][0]
print(f"The second most repeated number is: {second_most_repeated_number}")

third_most_repeated_number = number_counts.most_common(3)[2][0]
print(f"The third most repeated number is: {third_most_repeated_number}")  

least_repeated_number = number_counts.most_common()[-1][0]
print(f"The least repeated number is: {least_repeated_number}")
Second_least_repeated_number = number_counts.most_common()[-2][0]
print(f"The second least repeated number is: {Second_least_repeated_number}")
third_least_repeated_number = number_counts.most_common()[-3][0]
print(f"The third least repeated number is: {third_least_repeated_number}")