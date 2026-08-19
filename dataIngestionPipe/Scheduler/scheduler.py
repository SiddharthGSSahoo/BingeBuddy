import time
import schedule

from Scheduler.dailyDiscovery import runDailyDiscovery
from Scheduler.dailyDetails   import runDailyDetails
from Scheduler.dailyRefresh   import runDailyRefresh
#######################################################################################################
#######################################################################################################
#######################################################################################################
def runDailyETL():
    print("\n========================================")
    print("        DAILY ETL PIPELINE STARTED")
    print("========================================")

    try:
        runDailyDiscovery()
        runDailyDetails()
        runDailyRefresh()
        print("\n========================================")
        print("        DAILY ETL PIPELINE COMPLETE")
        print("========================================")
    except Exception as error:
        print("\n========================================")
        print("        DAILY ETL PIPELINE FAILED")
        print(f"ERROR: {error}")
        print("========================================")

"""Testing...
schedule.every(1).minutes.do(
    runDailyETL
)
"""
schedule.every().day.at("02:00").do(
    runDailyETL
)

print("Scheduler Started.")
print("Next ETL Run: Everyday At 02:00")
while True:
    schedule.run_pending()
    time.sleep(60)