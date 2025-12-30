grades=[85,92,78,90,88]
grades.append(95)
avg_grades= sum(grades)/ len(grades)
print(f"average grades:{avg_grades:.2f}")
hgst_grades=max(grades)
lwst_grades=min(grades)
print(f"highest grades:{hgst_grades}")
print(f"lowest grades:{lwst_grades}")