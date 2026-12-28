def simulate(min_wage,workers=1000,avg_wage=12000,elasticity=-0.1):
    affected=0.4; raise_pct=max(min_wage/avg_wage-1,0)
    jobs_change=elasticity*raise_pct*affected
    income_gain=workers*affected*(min_wage-avg_wage) if min_wage>avg_wage else 0
    print(f"Min wage Rs{min_wage}: affected workers {workers*affected:.0f}, extra monthly income pool Rs{income_gain:,.0f}, modelled jobs change {jobs_change:.1%} (elasticity {elasticity})")
def main():
    for wage in (10000,15000,20000,25000): simulate(wage)
    print("Real effects depend on enforcement, productivity and local labour markets.")
if __name__=="__main__": main()
