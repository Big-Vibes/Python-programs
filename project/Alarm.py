from playsound import playsound
import time

CLEAR = "\033[2J"
CLEAR_AND_RETURN = "\033[H"

def alarm (seconds):
    timeElapsed = 0
    print(CLEAR)
    while timeElapsed < seconds:
        time.sleep(1)
        timeElapsed += 1

        timeLeft = seconds - timeElapsed
        MinutesLeft =timeLeft // 60
        secondsLeft = timeLeft % 60

        print(f"{CLEAR_AND_RETURN}Alarm will sound in:{MinutesLeft:02d}:{secondsLeft:02d}")

    playsound("project\prayer-worship-piano-grateful-merciful-music-308564.mp3")

minites = int(input("Enter the number of minutes for the alarm: "))
seconds = int(input("Enter the number of seconds for the alarm: "))
total_seconds = minites * 60 + seconds



alarm(total_seconds)
