n=input()
m1,m2,m3,m4,m5=int(input()),int(input()),int(input()),int(input()),int(input())
tot=m1+m2+m3+m4+m5
avg=float(tot/5)
print(f"Name of the Student:{n}")
print(f"Total Mark:{tot}")
print(f"Average Mark:{avg:.1f}")
if(avg>=90):
    print(f"Grade Mark:A")
elif(avg>=80):
    print(f"Grade Mark:B")
elif(avg>=70):
    print(f"Grade Mark:C")
elif(avg>=60):
    print(f"Grade Mark:D")
elif(avg>=50):
    print(f"Grade Mark:E")
elif(avg<50):
    print(f"Grade Mark:Fail")
else:
    print(f"Invalid Mark")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna