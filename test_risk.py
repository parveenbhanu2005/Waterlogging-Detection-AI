from analysis.risk_analyzer import calculate_risk

values = [0.10, 0.25, 0.60]

for value in values:
    print(f"Overlap: {value:.2f} --> Risk: {calculate_risk(value)}")