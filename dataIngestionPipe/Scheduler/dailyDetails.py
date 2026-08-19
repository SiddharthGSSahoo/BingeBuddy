from ETL.processETL import runDetailsPipeline
def runDailyDetails():
    print("\n========== DAILY DETAILS ==========")
    runDetailsPipeline(
        batchSize=100
    )
    print("========== DETAILS COMPLETE ==========\n")