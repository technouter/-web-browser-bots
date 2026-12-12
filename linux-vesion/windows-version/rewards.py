import webbrowser
import keyboard
import time 

def rewards():
    webbrowser.open("https://rewards.bing.com/dashboard")
    time.sleep(17)
    
    #Daily Set
    for i in range(11):
        keyboard.send("tab")
        time.sleep(0.3)
    keyboard.send("Enter")
    time.sleep(7)
    keyboard.send("ctrl+w")
    time.sleep(3)

    keyboard.send("tab")
    time.sleep(0.3)
    keyboard.send("Enter")
    time.sleep(7)
    keyboard.send("ctrl+w")
    time.sleep(3)
            
    keyboard.send("tab")
    time.sleep(0.3)
    keyboard.send("Enter")
    time.sleep(7)
    keyboard.send("ctrl+w")
    time.sleep(3)
                          
    #Claim Rewards
    keyboard.send("f5")
    time.sleep(7)
    for i in range(7):
        keyboa      
                
                        
                        rd.send("tab")
        time.sleep(0.3)
    keyboard.send("Enter")
    time.sleep(7)
    for i in range(2):
        keyboard.send("tab")
        time.sleep(0.3)
    keyboard.send("Enter")
    time.sleep(7)
    
    #Close Browser
    keyboard.send("ctrl+w")
    print("Rewards claimed!")   

rewards()