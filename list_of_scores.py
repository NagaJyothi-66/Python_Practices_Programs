n = int(input())
scores = []
#Read and store all scores
for i in range(n):

    score=int(input())

    scores.append(score)

search_score = int(input())

highest=max(scores)

lowest=min(scores)

total=sum(scores)

# Display the highest, lowest and total scores

# Display whether search_score is present

print("Highest Score:", highest)

print("Lowest Score:", lowest)

print("Total Score:", total)

if search_score in scores:

    print("Search Result: Found")

else:

    print("Search Result: Not Found")