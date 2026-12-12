import webbrowser
import time   
from pynput.keyboard import Controller as KeyboardController, Key
keyboard = KeyboardController()

def threads():
    #Open browser on threaqds home page
    webbrowser.open(f"https://www.threads.com/")
    time.sleep(7)

    #Click in new thread button
    for i in range(8):
        keyboard.press(Key.tab)
        keyboard.release(Key.tab)                                           
        time.sleep(0.3)
    keyboard.press(Key.enter)
    keyboard.release(Key.enter)
    time.sleep(3)
    
    #Read first line of threads.txt
    with open("threads.txt", "r", encoding="utf-8") as post:
        thread = post.readline()
    print(thread)
    for char in thread:
        keyboard.type(char)
        time.sleep(0.3)
    time.sleep(1)
    
    #Clear first line of threads.txt
    with open("threads.txt", "r", encoding="utf-8") as text:
        firstline = text.read().splitlines(True)
    with open("threads.txt", "w", encoding="utf-8") as text:
        text.writelines(firstline[1:])
    with open("threads.txt", "r", encoding="utf-8") as text:
        thread = text.read()
    
    #Send threads
    for i in range(12):
        keyboard.press(Key.tab)
        keyboard.release(Key.tab)
        time.sleep(0.5)
    keyboard.press(Key.enter)
    keyboard.release(Key.enter)
    time.sleep(7)

    #Close browser tab
    keyboard.press(Key.ctrl)
    keyboard.press('w')
    keyboard.release('w')
    keyboard.release(Key.ctrl)  

    print("Posted successfully!")

threads()                 




                        