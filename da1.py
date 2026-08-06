faculty = [
    {
        "Faculty ID": "F101",
        "Faculty Name": "Dr. Ravi",
        "Department": "CSE",
        "Publications": 50,
        "H-index": 25,
        "Project Budget Requested": 120000,
        "Industry Collaboration Score": 80
    },
    {
        "Faculty ID": "F102",
        "Faculty Name": "Dr. Priya",
        "Department": "ECE",
        "Publications": 40,
        "H-index": 20,
        "Project Budget Requested": 90000,
        "Industry Collaboration Score": 75
    },
    {
        "Faculty ID": "F103",
        "Faculty Name": "Dr. Arun",
        "Department": "CSE",
        "Publications": 60,
        "H-index": 30,
        "Project Budget Requested": 150000,
        "Industry Collaboration Score": 90
    },
    {
        "Faculty ID": "F104",
        "Faculty Name": "Dr. Meena",
        "Department": "MECH",
        "Publications": 35,
        "H-index": 18,
        "Project Budget Requested": 70000,
        "Industry Collaboration Score": 65
    }
]

# 1. Calculate Research Score
for f in faculty:
    score = (0.4 * f["Publications"]) + (0.3 * f["H-index"]) + (0.3 * f["Industry Collaboration Score"])
    f["Research Score"] = round(score, 2)

# 2. Allocate Grants
for f in faculty:
    if f["Research Score"] >= 60:
        f["Grant"] = 150000
    elif f["Research Score"] >= 50:
        f["Grant"] = 100000
    elif f["Research Score"] >= 40:
        f["Grant"] = 50000
    else:
        f["Grant"] = 25000

# 3. Faculty receiving grants above $100000
print("Faculty Receiving Grants Above $100000")
for f in faculty:
    if f["Grant"] > 100000:
        print(f["Faculty Name"], "-", f["Grant"])

# 4. Department receiving maximum funding
dept = {}
for f in faculty:
    d = f["Department"]
    dept[d] = dept.get(d, 0) + f["Grant"]

max_dept = max(dept, key=dept.get)
print("\nDepartment Receiving Maximum Funding")
print(max_dept, "-", dept[max_dept])

# 5. Rank Faculty Members
ranking = sorted(faculty, key=lambda x: x["Research Score"], reverse=True)

print("\nFaculty Rankings")
for i, f in enumerate(ranking, 1):
    print(i, f["Faculty Name"], "-", f["Research Score"])

# 6. Average Research Score
avg = sum(f["Research Score"] for f in faculty) / len(faculty)
print("\nAverage Research Score:", round(avg, 2))

# 7. Top Performer
top = ranking[0]
print("\nTop Performer")
print(top["Faculty Name"], "-", top["Research Score"])

# 8. Save Rankings to File
with open("rankings.txt", "w") as file:
    for i, f in enumerate(ranking, 1):
        file.write(f"{i}. {f['Faculty Name']} - {f['Research Score']}\n")

print("\nRankings Saved Successfully.")

# 9. Read Rankings Back
print("\nReading Rankings From File")
with open("rankings.txt", "r") as file:
    print(file.read())

# 10. Handle Invalid Budgets
print("Budget Validation")
for f in faculty:
    try:
        if f["Project Budget Requested"] < 0:
            raise ValueError("Invalid Budget")
        print(f["Faculty Name"], "- Budget is Valid")
    except ValueError as e:
        print(f["Faculty Name"], "-", e)