from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.ie.service import Service

def test_sort(browserInstance):
    driver = browserInstance
    vegTablesort = []
    driver.maximize_window()
    driver.implicitly_wait(5)
    driver.get("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    driver.find_element(By.XPATH,"//span[text()='Veg/fruit name']").click()
    vegName = driver.find_elements(By.XPATH,"//tr/td[1]")
    for veg in vegName:
        vegTablesort.append(veg.text)
    print("Vegitables in list :",vegTablesort)
    originalveglist = vegTablesort.copy()
    vegTablesort.sort()
    assert vegTablesort == originalveglist