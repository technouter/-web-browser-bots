import webbrowser
import time
import random       
from pynput.keyboard import Controller as KeyboardController, Key
keyboard = KeyboardController()

def search():
    topics = [
    "artificial intelligence", "machine learning", "deep learning", "neural network",
    "cloud computing", "big data", "cybersecurity", "blockchain", "virtual reality",
    "augmented reality", "internet of things", "5G", "quantum computing", "data mining",
    "open source", "API", "framework", "algorithm", "encryption", "serverless",
    "microservices", "DevOps", "containerization", "Kubernetes", "Docker",
    "edge computing", "digital twin", "metaverse", "smart contract", "NFT",
    "data science", "robotics", "autonomous vehicle", "wearable tech", "smartphone",
    "semiconductor", "GPU", "CPU", "cloud storage", "database", "SQL", "NoSQL",
    "virtual machine", "operating system", "Linux", "Windows", "macOS",
    "RPG", "MMORPG", "FPS", "battle royale", "sandbox", "open world", "quest",
    "loot box", "multiplayer", "single player", "co-op", "PvP", "PvE",
    "level up", "boss fight", "checkpoint", "save point", "respawn", "DLC",
    "expansion pack", "season pass", "modding", "speedrun", "console", "PC gaming",
    "PlayStation", "Xbox", "Nintendo Switch", "Steam", "Epic Games", "Game Pass",
    "controller", "joystick", "VR headset", "gamer tag", "leaderboard", "tournament",
    "eSports", "LAN party", "questline", "skill tree", "inventory", "crafting",
    "character customization", "skins", "battle pass", "guild", "clan",
    "blockbuster", "box office", "trailer", "director", "screenwriter", "cinematography",
    "special effects", "CGI", "soundtrack", "score", "sequel", "prequel", "reboot",
    "remake", "franchise", "adaptation", "biopic", "documentary", "short film",
    "feature film", "indie film", "film festival", "Oscar", "Academy Awards",
    "Golden Globe", "Cannes", "Sundance", "red carpet", "premiere", "casting",
    "screenplay", "script", "storyboard", "production", "post-production",
    "editing", "voice acting", "motion capture", "cinema", "IMAX",
    "pilot episode", "season finale", "cliffhanger", "spin-off", "crossover",
    "sitcom", "drama", "thriller", "sci-fi", "fantasy", "crime series",
    "soap opera", "mini-series", "limited series", "anthology", "streaming",
    "binge-watching", "Netflix", "HBO", "Disney Plus", "Prime Video", "Hulu",
    "Apple TV+", "Peacock", "Paramount+", "episode arc", "character development",
    "plot twist", "flashback", "flashforward", "cold open", "credits",
    "opening theme", "soundtrack", "showrunner", "production company",
    "shonen", "shojo", "isekai", "mecha", "slice of life", "fantasy anime",
    "manga", "light novel", "OVA", "OP", "ED", "filler episode", "canon",
    "arc", "power-up", "transformation", "sensei", "senpai", "kawaii",
    "tsundere", "yandere", "otaku", "cosplay", "anime convention",
    "fan service", "subbed", "dubbed", "anime studio", "Shonen Jump",
    "Crunchyroll", "Funimation", "Aniplex", "Studio Ghibli", "Toei Animation",
    "Madhouse", "Bones", "MAPPA", "Kyoto Animation", "Gainax"
    ]

    for i in range(21):
        webbrowser.open("https://www.bing.com/")
        time.sleep(7)
        keyword = random.choice(topics)
        for char in keyword:
            keyboard.type(char)
            time.sleep(0.3)
        time.sleep(1)
        keyword = random.choice(topics)
        time.sleep(1)
        keyboard.press(Key.space)
        keyboard.release(Key.space)
        for char in keyword:
                keyboard.type(char)
                time.sleep(0.3)
        time.sleep(1)
        keyboard.press(Key.enter)
        keyboard.release(Key.enter)
        time.sleep(17)
        keyboard.press(Key.ctrl)
        keyboard.press('w')
        keyboard.release('w')
        keyboard.release(Key.ctrl)
        print(keyword + " searched!")
        time.sleep(17)  

search()




                        