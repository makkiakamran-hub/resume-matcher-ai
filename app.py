print("Resume Matcher AI")
resume = "python html css"
job = "python html javascript"
print (resume)
print(job)
r = set(resume.split())
j = set(job.split())
m = r & j
print("Matched:", m)
score = len(m) * 100 / len(j)
print("score:", score)
missing= j-r 
print("Missing", missing)
