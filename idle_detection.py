import time
from pynput import keyboard, mouse

IDLE_THRESHOLD = 300  # 5 minutes
last_activity  = time.time()
idle_triggered = False
stop_flag      = False

def on_activity(*args):
    global last_activity, idle_triggered
    last_activity  = time.time()
    idle_triggered = False

def start_listeners():
    kb = keyboard.Listener(on_press=on_activity)
    ms = mouse.Listener(on_move=on_activity, on_click=on_activity)
    kb.start()
    ms.start()
    return kb, ms

def monitor_idle(callback=None):
    global idle_triggered, stop_flag
    kb, ms = start_listeners()
    print(f"Idle Detection started. Threshold: {IDLE_THRESHOLD//60} mins")

    try:
        while not stop_flag:
            idle_secs = time.time() - last_activity
            mins = int(idle_secs // 60)
            secs = int(idle_secs % 60)
            print(f"\rIdle time: {mins:02d}:{secs:02d}", end="")

            if idle_secs >= IDLE_THRESHOLD and not idle_triggered:
                idle_triggered = True
                print("\nIDLE DETECTED!")
                if callback:
                    callback()

            time.sleep(1)
    except KeyboardInterrupt:
        print("\nStopped.")
        kb.stop()
        ms.stop()

if IDLE_THRESHOLD == "_main_":
    monitor_idle(callback=lambda: print("Idle callback!"))