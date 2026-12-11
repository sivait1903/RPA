from playwright.sync_api import sync_playwright
from datetime import datetime


#Chromium launch #Weathersite #Extract the data #screenshot #final 

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    
    page = browser.new_page()
    page.goto("https://www.weather.com")
    page.wait_for_load_state("networkidle")
    page.screenshot(path="Weather_final.png")

    print("Weather site opened successfully")
    weather_data = page.inner_text("div.CurrentConditions--primary--2SVPh")
    print("Weather data extracted successfully")

    print("Saving the weather data to a text file...")
    with open("weather_data.txt", "w") as f:
        f.write(f"weather data for pikesville, MD on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(weather_data)

    browser.close()
print("Weather data saved to weather_data.txt successfully")
