from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time


service = Service(executable_path="./ressources/chromedriver")
driver = webdriver.Chrome(service=service)
driver.get("https://www.dataagents.io/")

time.sleep(10)
driver.quit()
