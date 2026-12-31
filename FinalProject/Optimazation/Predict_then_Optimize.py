import pulp
import pandas as pd

def execute_cambodian_rice_pipeline():
    # Setup baseline data structures
    c_purchase = 200.0
    p_revenue = 450.0
    q_penalty = 600.0

    scenarios = {
        1: {"demand": 400, "prob": 0.40, "name": "Dry Drought"},
        2: {"demand": 1200, "prob": 0.60, "name": "High-Yield Monsoon"}
    }

    # ---------------------------------------------------------
    # CONFIGURATION 1: STOCHASTIC TWO-STAGE OPTIMIZATION
    # ---------------------------------------------------------
    stoch_prob = pulp.LpProblem("Stochastic_Agricultural_Recourse", pulp.LpMinimize)
    x_stoch = pulp.LpVariable("Stoch_Order_Volume", lowBound=0, cat='Continuous')

    # Recourse variables
    y_sales = {s: pulp.LpVariable(f"Stoch_Sales_s{s}", lowBound=0, cat='Continuous') for s in scenarios}
    z_short = {s: pulp.LpVariable(f"Stoch_Shortage_s{s}", lowBound=0, cat='Continuous') for s in scenarios}

    # Minimize expected net costs (Cost - Revenue + Penalty)
    expected_cost = pulp.lpSum([
        scenarios[s]["prob"] * (c_purchase * x_stoch - p_revenue * y_sales[s] + q_penalty * z_short[s])
        for s in scenarios
    ])
    stoch_prob += expected_cost

    for s in scenarios:
        stoch_prob += y_sales[s] <= x_stoch
        stoch_prob += y_sales[s] <= scenarios[s]["demand"]
        stoch_prob += x_stoch + z_short[s] >= scenarios[s]["demand"]

    stoch_prob.solve(pulp.PULP_CBC_CMD(msg=False))

    # ---------------------------------------------------------
    # CONFIGURATION 2: ROBUST MIN-MAX ADVOCACY
    # ---------------------------------------------------------
    robust_prob = pulp.LpProblem("Robust_Worst_Case_Defense", pulp.LpMinimize)
    x_robust = pulp.LpVariable("Robust_Order_Volume", lowBound=0, cat='Continuous')
    worst_case_bound = pulp.LpVariable("Worst_Case_Cost_Bound", cat='Continuous')

    robust_prob += worst_case_bound

    # Structural variables for evaluating worst-case realizations
    yr_sales = {s: pulp.LpVariable(f"Rob_Sales_s{s}", lowBound=0, cat='Continuous') for s in scenarios}
    zr_short = {s: pulp.LpVariable(f"Rob_Shortage_s{s}", lowBound=0, cat='Continuous') for s in scenarios}

    for s in scenarios:
        robust_prob += yr_sales[s] <= x_robust
        robust_prob += yr_sales[s] <= scenarios[s]["demand"]
        robust_prob += x_robust + zr_short[s] >= scenarios[s]["demand"]
        # Enforce that the worst-case bound is greater than or equal to any individual scenario cost
        robust_prob += worst_case_bound >= (c_purchase * x_robust - p_revenue * yr_sales[s] + q_penalty * zr_short[s])

    robust_prob.solve(pulp.PULP_CBC_CMD(msg=False))

    # Compile performance comparison metrics
    print("=== BATTAMBANG LOGISTICS OPTIMIZATION ENGINE ===")
    print(f"Stochastic Strategy Order Allocation : {x_stoch.varValue:.2f} Tons")
    print(f"Robust Strategy Order Allocation     : {x_robust.varValue:.2f} Tons")
    print(f"Stochastic Expected Net Value        : ${-pulp.value(stoch_prob.objective):,.2f}")
    print(f"Robust Guaranteed Worst-Case Value   : ${-pulp.value(worst_case_bound):,.2f}")

if __name__ == "__main__":
    execute_cambodian_rice_pipeline()
