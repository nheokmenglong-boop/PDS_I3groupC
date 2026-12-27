import pulp


def solve_stochastic_newsvendor():
    # Define problem context
    prob = pulp.LpProblem("Stochastic_Newsvendor_Benchmark", pulp.LpMaximize)

    # Structural constants
    cost = 3.0
    price = 5.0
    scenarios = {
        1: {"demand": 50, "prob": 1 / 3},
        2: {"demand": 100, "prob": 1 / 3},
        3: {"demand": 150, "prob": 1 / 3},
    }

    # First-stage decision variable (PuLP 4 syntax)
    x = prob.add_variable("Order_Quantity", lowBound=0, cat="Continuous")

    # Second-stage recourse variables (PuLP 4 syntax)
    y = {
        s: prob.add_variable(f"Sales_Scenario_{s}", lowBound=0, cat="Continuous")
        for s in scenarios
    }

    # Objective Function: Expected Profit
    prob += pulp.lpSum(
        [
            scenarios[s]["prob"] * (price * y[s] - cost * x)
            for s in scenarios
        ]
    )

    # Physical operational constraints
    for s in scenarios:
        prob += y[s] <= x, f"Sales_Cap_By_Order_Scenario_{s}"
        prob += y[s] <= scenarios[s]["demand"], f"Sales_Cap_By_Demand_Scenario_{s}"

    # Solve Linear system
    prob.solve(pulp.PULP_CBC_CMD(msg=False))

    print("=== STOCHASTIC RECOURSE SOLUTION ===")
    print(f"Optimal Continuous Order Size (x): {x.varValue:.2f}")
    print(f"Maximized Expected System Profit: ${pulp.value(prob.objective):.2f}")


if __name__ == "__main__":
    solve_stochastic_newsvendor()
