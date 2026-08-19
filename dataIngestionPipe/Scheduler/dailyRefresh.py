from ETL.processETL import runRefreshPipeline
def runDailyRefresh():
    print("\n========== DAILY REFRESH ==========")
    runRefreshPipeline(
        batchSize=100
    )
    print("========== REFRESH COMPLETE ==========\n")