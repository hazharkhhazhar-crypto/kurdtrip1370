from pynput import keyboard

print("کلیدها را بزن، برای خروج ESC را بزن")

def on_press(key):
    try:
        print("Key:", key.char)
    except:
        print("Special:", key)

    if key == keyboard.Key.esc:
        return False

with keyboard.Listener(on_press=on_press) as listener:
    listener.join()