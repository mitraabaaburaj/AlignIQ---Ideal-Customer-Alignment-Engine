from config.icp_config import ICP
from agents.marketing_agent import run_marketing_agent
from agents.sales_agent import run_sales_agent
from agents.product_agent import run_product_agent

def simulate_scenario(scenario, data):
    simulated_icp = {**ICP, **scenario}

    mkt = run_marketing_agent(data["leads"], simulated_icp)
    sales = run_sales_agent(data["deals"], simulated_icp)
    product = run_product_agent(data["usage"], simulated_icp)

    projected_overall = round((mkt["score"] + sales["score"] + product["score"]) / 3, 2)

    current_mkt = run_marketing_agent(data["leads"], ICP)
    current_sales = run_sales_agent(data["deals"], ICP)
    current_product = run_product_agent(data["usage"], ICP)
    current_overall = round((current_mkt["score"] + current_sales["score"] + current_product["score"]) / 3, 2)

    delta = round(projected_overall - current_overall, 2)
    impact = "positive" if delta > 0 else "negative" if delta < 0 else "neutral"

    return {
        "scenario_applied": scenario,
        "projected_scores": {"marketing": mkt["score"], "sales": sales["score"], "product": product["score"], "overall": projected_overall},
        "current_overall": current_overall,
        "delta": delta,
        "impact": impact,
        "summary": f"Changing target to '{scenario}' would shift overall alignment by {delta}% ({impact} impact)."
    }