from datetime import datetime
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://www.cricbuzz.com/", wait_until="domcontentloaded")
    page.wait_for_selector("text=RSAW", timeout=20000)   # wait until the match card appears
    page.screenshot(path="Cricbuzz_final.png")
    print("Cricbuzz site opened successfully")

    # Find the card that contains both team names
    card = page.locator("a, div").filter(has_text="RSAW").filter(has_text="INDW").last
    raw = card.inner_text()

    # Clean up: remove blank lines and join into one line per item
    lines = [line.strip() for line in raw.splitlines() if line.strip()]
    score = "\n".join(lines)
    print("Score data extracted successfully")
    print(score)

    with open("score.txt", "w", encoding="utf-8") as f:
        f.write(f"RSAW vs INDW score on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(score)

    browser.close()

print("Score saved to score.txt successfully")