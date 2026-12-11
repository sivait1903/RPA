from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()

    page1 = context.new_page()
    page1.goto("https://www.thehindu.com/")

#Navigation
    page2 = context.new_page() 
    page2.goto("https://www.weather.com")
    page2.screenshot(path="Weather.png")


#Clicking
    page2.click("text=weather")
    page2.screenshot(path="weather_text.png")

'''
#typing
page.fill("input[name='q']", "Playwright")
page.press("input[name='q']", "Enter")
page.screenshot(path="search.png")

#waiting for elements
page.wait_for_selector("text=Playwright")
page.screenshot(path="search_results.png")

#Extracting information
title = page.title()
print(f"Page title: {title}")
'''
browser.close()

