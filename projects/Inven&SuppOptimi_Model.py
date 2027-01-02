import pulp

# 1. Define the problem
model = pulp.LpProblem('Minimize_Shipping_Cost', pulp.LpMinimize)

# 2. Decision Variables (Units shipped from Warehouse A and B)
ship_A = pulp.LpVariable('Ship_From_Warehouse_A', lowBound=0, cat='Integer')
ship_B = pulp.LpVariable('Ship_From_Warehouse_B', lowBound=0, cat='Integer')

# 3. Objective Function: Warehouse A costs $4/unit, Warehouse B costs $6/unit
model += 4 * ship_A + 6 * ship_B, 'Total_Shipping_Cost'

# 4. Constraints
model += ship_A + ship_B >= 150, 'Minimum_Demand_Met'  # Store needs at least 150 units
model += ship_A <= 90, 'Warehouse_A_Capacity'  # Warehouse A only has 90 units
model += ship_B <= 100, 'Warehouse_B_Capacity'  # Warehouse B only has 100 units

# 5. Solve and Output
model.solve(pulp.PULP_CBC_CMD(msg=False))
print('Status:', pulp.LpStatus[model.status])
print(f'Ship from Warehouse A: {ship_A.varValue} units')
print(f'Ship from Warehouse B: {ship_B.varValue} units')
print(f'Minimum Total Cost: ${pulp.value(model.objective):.2f}')
