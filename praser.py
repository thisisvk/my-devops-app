with open("app.log") as f:
    lines=f.readlines()
counts={"INFO":0,"ERROR":0,"WARNING":0}
errors=[]

for line in lines:
    for level in counts:
        if level in line:
            counts[level]+=1
            if level== "ERROR":
                errors.append(line)

print(counts)
for e in errors:
    print(e.strip())
with open("errors.log","w") as e:
    e.writelines(errors)