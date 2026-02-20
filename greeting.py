from pyscript import document, when #type:ignore
from js import window #type:ignore

# --- 1. คลาสแม่ (Greeting) ---
class Greeting:
    def __init__(self):
        self.sound_text = ""
        self.display_text = ""

    def make_noise(self):
        # สั่งให้ Browser พูด (Speech Synthesis)
        if self.sound_text:
            utterance = window.SpeechSynthesisUtterance.new(self.sound_text)
            utterance.lang = "th-TH" 
            window.speechSynthesis.speak(utterance)
        return self.display_text

# --- 2. คลาสลูก (เสียงการทักทาย)---
class Morning(Greeting):
    def __init__(self):
        super().__init__()
        self.sound_text = "สวัสดีตอนเช้า ขอให้วันนี้เป็นวันที่ดีนะ"
        self.display_text = "🌅 สวัสดีตอนเช้า"



class Afternoon(Greeting):
    def __init__(self):
        super().__init__()
        self.sound_text = "สวัสดีตอนบ่าย ขอให้มีความสุขตลอดวัน"
        self.display_text = "☀️ สวัสดีตอนบ่าย"


class Evening(Greeting):
    def __init__(self):
        super().__init__()
        self.sound_text = "สวัสดีตอนเย็น พักผ่อนให้เต็มที่นะ"
        self.display_text = "🌇 สวัสดีตอนเย็น"


class Night(Greeting):
    def __init__(self):
        super().__init__()
        self.sound_text = "ราตรีสวัสดิ์ ฝันดีนะ"
        self.display_text = "🌙 ราตรีสวัสดิ์"

@when("click", "#btn_sound")
def play_sound(event):
    # ดึงค่าจากตัวเลือก (Dropdown/Select) ในหน้าเว็ป
    choice = document.getElementById("greeting_selector").value
    greeting = None
    
    if choice == "morning": 
        greeting = Morning()
    elif choice == "afternoon":
        greeting = Afternoon()
    elif choice == "evening":
        greeting = Evening()
    elif choice == "night": 
        greeting = Night()
    
    if greeting:
         text = greeting.make_noise()
         document.getElementById("output").innerText = text