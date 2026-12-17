s1=input()

s2=input()

s3=input()

s4=input()

s5=input()

skill = [s1,s2,s3, s4, s5]

skills=tuple(skill)

print("Skill Record:", skills)

print("First Three:", skills[:3])

print("Last Two:", skills[3:])

print("Alternate Skills:",skills[::2])

print("Reversed Skills:",skills[::-1])

# Read and store five