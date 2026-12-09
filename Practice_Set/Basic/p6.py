#Calculate simple interest and compound interest.

def si(p,r,t):
    return (p*r*t)/100

def ci(p,r,t):
    return p*(1+r/100)**t-p


p = float(input("Enter the value of principal: "))
r = float(input("Enter the value of rate in %: "))
t = float(input("Enter the value of time in years: "))

print("Simple Interest",round(si(p,r,t),2))
print("Compound Interest",round(ci(p,r,t),2))