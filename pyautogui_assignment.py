import os
import time
import pyautogui
from datetime import datetime

#file_path = r"C:\Users\garun\OneDrive\Desktop\Sivakumar\monthly_expense.xlsx"   # change to your real path

#os.startfile(file_path)        # opens the file in Excel
#time.sleep(5)                  # wait for Excel to load

#pyautogui.hotkey('ctrl', 'home')    # go to cell A1
#pyautogui.hotkey('ctrl', 'space')   # select the whole column A
#pyautogui.hotkey('ctrl', 'c') 

pyautogui.press('win')            # open the Start menu
time.sleep(1)
pyautogui.write('chrome')          # search for Chrome
time.sleep(1)
pyautogui.press('enter')          # launch Chrome
time.sleep(5)        
pyautogui.typewrite('Nvidia today stock price')          # launch Chrome
time.sleep(5)   
pyautogui.press('enter') 
time.sleep(5) 
#print(pyautogui.position())
#pyautogui.displayMousePosition()



PRICE_X, PRICE_Y = 497, 797         # replace with your coordinates from step 1
time.sleep(5) 
pyautogui.doubleClick(PRICE_X, PRICE_Y) 
pyautogui.hotkey('ctrl', 'c')             # copy it
time.sleep(0.5)

pyautogui.press('win')            # open the Start menu
time.sleep(1)
pyautogui.write('excel')          # search for Excel
time.sleep(1)
pyautogui.press('enter')          # launch Excel
time.sleep(5)                     # wait for Excel to load
pyautogui.press('enter')          # choose "Blank workbook" on the start screen
time.sleep(2)
pyautogui.write("Stock Price")     # type the message
pyautogui.press('tab') 
pyautogui.write("Name of the stock")     # type the message
pyautogui.press('enter')  
time.sleep(2)

pyautogui.hotkey('ctrl', 'v')             # paste the copied price into the active cell
time.sleep(5)
pyautogui.press('tab')                             # move to the next column (B1)
pyautogui.write("Nvidia Corp")     # type the message
pyautogui.press('enter')   

now = datetime.now()
filename = f"daily_report_{now:%Y-%m-%d_%H-%M-%S}.xlsx"
# Example result: daily_report_2026-12-10_00-15-30.xlsx

pyautogui.press('f12')            # opens the Save As dialog in Excel
time.sleep(2)                     # wait for the dialog
pyautogui.write(filename, interval=0.02)
pyautogui.press('enter')        # save
time.sleep(2)

pyautogui.screenshot('final_excel_sheet.png')