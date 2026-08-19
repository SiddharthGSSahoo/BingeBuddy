from ETL.processETL import runDiscoveryPipeline
def runDailyDiscovery():
    print("\n========== DAILY DISCOVERY ==========")
    runDiscoveryPipeline(
        startYear=2026,
        endYear=2026
    )
    print("========== DISCOVERY COMPLETE ==========\n")