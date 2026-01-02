from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
import time

# Open Chrome browser
driver = webdriver.Chrome()

# Website to scrape (safe demo site)
driver.get("https://realpython.github.io/fake-jobs/")

while True:
    jobs = driver.find_elements(By.CLASS_NAME, "card-content")
    data = []

    for job in jobs:
        title = job.find_element(By.CLASS_NAME, "title").text
        company = job.find_element(By.CLASS_NAME, "company").text
        location = job.find_element(By.CLASS_NAME, "location").text

        data.append({
            "Job Title": title,
            "Company": company,
            "Location": location
        })

    df = pd.DataFrame(data)
    df.to_csv("jobs_live.csv", index=False)

    print("✅ Data saved. Updating again in 5 minutes...")
    time.sleep(300)   # wait 5 minutes
