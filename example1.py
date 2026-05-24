import pypsa

# Create network
n = pypsa.Network()

# Add buses
n.add("Bus", "zone_1")
n.add("Bus", "zone_2")

# Add loads
n.add("Load", "load_1", bus="zone_1", p_set=500)
n.add("Load", "load_2", bus="zone_2", p_set=1500)

# Add generators
n.add(
    "Generator",
    "gen_1",
    bus="zone_1",
    p_nom=2000,
    marginal_cost=10,
    marginal_cost_quadratic=0.005,
)
n.add(
    "Generator",
    "gen_2",
    bus="zone_2",
    p_nom=2000,
    marginal_cost=13,
    marginal_cost_quadratic=0.01,
)

# Add transmission line
n.add("Line", "line_1", bus0="zone_1", bus1="zone_2", x=0.01, s_nom=400)

# Optimize network
n.optimize()

# Access results
print(n.generators_t.p)
print(n.buses_t.marginal_price)
print(n.lines_t.p1)

# Calculate congestion rent
congestion_rent = n.buses_t.marginal_price.eval("zone_2 - zone_1") * n.lines_t.p0["line_1"]
print(congestion_rent)
