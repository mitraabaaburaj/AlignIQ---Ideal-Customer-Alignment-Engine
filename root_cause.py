def explain_root_cause(mkt, sales, product):
    scores = {"marketing": mkt["score"], "sales": sales["score"], "product": product["score"]}
    worst_dept = min(scores, key=scores.get)
    worst_score = scores[worst_dept]

    explanations = {
        "marketing": f"Marketing is the primary cause of drift (score: {worst_score}%). Incoming leads are not matching the target ICP. Review ad targeting and campaign audience settings.",
        "sales": f"Sales is the primary cause of drift (score: {worst_score}%). The sales team is closing deals outside the target segment. Introduce ICP-based deal qualification rules.",
        "product": f"Product usage is the primary cause of drift (score: {worst_score}%). Non-target users are dominating product usage. Audit feature requests against ICP."
    }

    return {
        "root_cause_department": worst_dept,
        "explanation": explanations[worst_dept],
        "all_departments_drifting": all(s < 60 for s in scores.values()),
        "scores_summary": scores
    }