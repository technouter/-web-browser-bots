import webbrowser
import time     
from pynput.keyboard import Controller as KeyboardController, Key
keyboard = KeyboardController()

for i in range(7):
    #Read first line of text.txt
    with open("follow.txt", "r", encoding="utf-8") as text:
        idname = text.readline()
    print(idname)
    webbrowser.open(f"https://www.instagram.com/{idname}/")
    time.sleep(1.7)
    
    #Delete first line of text.txt
    with open("follow.txt", "r", encoding="utf-8") as text:
        firstline = text.read().splitlines(True)
    with open("follow.txt", "w", encoding="utf-8") as text:
        text.writelines(firstline[1:])
    with open("follow.txt", "r", encoding="utf-8") as text:
        thread = text.read()

   

print("Open all follow pages, now you can follow them manually.")