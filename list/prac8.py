feedback=["great service","very satisfied","could be better","excellent experience"]
feedback.append("not happy with the service")

pst_fdk_cnt=sum(1 for comment in feedback if "great " in comment.lower() or "excellent " in comment.lower())
print(f"positive feedback count:{pst_fdk_cnt}")
print("user feedback:")
for comment in feedback:
    print(f"-{comment}")

