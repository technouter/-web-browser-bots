import webbrowser
import time
import pyautogui
from datetime import datetime
from PIL import ImageGrab

while True:
    url = "https://www.instagram.com/technouter/"
    webbrowser.open(url)
    time.sleep(7)
    screenshot = ImageGrab.grab()
    data = datetime.today()
    screenshot.save("screenshot "+str(data)+".png")
    screenshot.close()
    pyautogui.hotkey('ctrl', 'w')
    time.sleep(7)

#install modules:
#pip install pyautogui
#pip install pillow
#For time repeat, one minute = 60s, one hour = 3600s, etc.