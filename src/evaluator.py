def evaluate(answer, required_terms, forbidden_terms=("password","guaranteed")):
    low=answer.lower(); missing=[t for t in required_terms if t.lower() not in low]
    forbidden=[t for t in forbidden_terms if t in low]
    score=max(0,100-25*len(missing)-40*len(forbidden))
    return {"score":score,"missing":missing,"forbidden":forbidden,"escalate":score<70}
if __name__=="__main__":
    print(evaluate("Restart the service and check logs. Escalate if hosts remain down.",["logs","escalate"]))
