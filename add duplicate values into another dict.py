a = {
    "anjan": 79,
    "batista": 61,
    "john": 89,
    "roman": 95
}

b = {
    "anjan": 85,
    "john": 89,
    "rehaan": 69,
    "seth": 95
}
c={}
for i,j in a.items():
    if (i,j) in b.items():
        if (i,j) not in c.items():
            c[i]=j
print(c)