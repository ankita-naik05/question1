w,h=68,1.7
b=w/(h**2)
if b<18.5:c="Underweight"
elif b<25:c="Normal"
else:c="Overweight"
print(f"BMI:{round(b,1)} Category:{c}")