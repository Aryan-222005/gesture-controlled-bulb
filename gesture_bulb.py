import cv2
import mediapipe as mp
import time
import asyncio
import sys
import threading
from pywizlight import wizlight, PilotBuilder

# =====================================================
# WINDOWS ASYNC FIX
# =====================================================
if sys.platform.startswith("win"):
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

# =====================================================
# ASYNC LOOP (BACKGROUND THREAD)
# =====================================================
loop = asyncio.new_event_loop()

def start_loop(loop):
    asyncio.set_event_loop(loop)
    loop.run_forever()

threading.Thread(target=start_loop, args=(loop,), daemon=True).start()

# =====================================================
# WIZ BULB SETUP
# =====================================================
BULB_IP = "192.168.1.22"   # ✅ FIXED IP

# =====================================================
# BULB CONTROL FUNCTIONS (FIXED)
# =====================================================
async def bulb_on():
    try:
        bulb = wizlight(BULB_IP)   # ✅ MUST be inside async
        await bulb.turn_on(PilotBuilder(brightness=255))
        print("✅ Bulb ON")
    except Exception as e:
        print("❌ ON error:", e)

async def bulb_off():
    try:
        bulb = wizlight(BULB_IP)
        await bulb.turn_off()
        print("✅ Bulb OFF")
    except Exception as e:
        print("❌ OFF error:", e)

# =====================================================
# HAND DETECTION SETUP
# =====================================================
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

# =====================================================
# GESTURE LOGIC
# =====================================================
last_gesture = None
gesture_start_time = 0
STABLE_TIME = 1.5

stable_gesture = "None"
last_action = None

last_bulb_command_time = 0
BULB_COOLDOWN = 2.5

# =====================================================
# MAIN LOOP
# =====================================================
while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    current_gesture = "No Hand"

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(
                frame, hand_landmarks, mp_hands.HAND_CONNECTIONS
            )

            lm = hand_landmarks.landmark

            fingers = [
                lm[8].y < lm[6].y,
                lm[12].y < lm[10].y,
                lm[16].y < lm[14].y,
                lm[20].y < lm[18].y
            ]

            if all(fingers):
                current_gesture = "OPEN PALM"
            elif not any(fingers):
                current_gesture = "FIST"
            else:
                current_gesture = "UNKNOWN"

    # ---------------- STABILITY CHECK ----------------
    if current_gesture == last_gesture:
        if time.time() - gesture_start_time > STABLE_TIME:
            stable_gesture = current_gesture
    else:
        last_gesture = current_gesture
        gesture_start_time = time.time()

    # ---------------- BULB CONTROL ----------------
    current_time = time.time()

    if stable_gesture == "OPEN PALM" and last_action != "ON":
        if current_time - last_bulb_command_time > BULB_COOLDOWN:
            print("👉 Trigger ON")
            future = asyncio.run_coroutine_threadsafe(bulb_on(), loop)
            try:
                future.result(timeout=3)
                last_action = "ON"
                last_bulb_command_time = current_time
            except Exception as e:
                print("❌ Execution error:", e)

    elif stable_gesture == "FIST" and last_action != "OFF":
        if current_time - last_bulb_command_time > BULB_COOLDOWN:
            print("👉 Trigger OFF")
            future = asyncio.run_coroutine_threadsafe(bulb_off(), loop)
            try:
                future.result(timeout=3)
                last_action = "OFF"
                last_bulb_command_time = current_time
            except Exception as e:
                print("❌ Execution error:", e)

    # ---------------- DISPLAY ----------------
    cv2.putText(frame, f"Detected: {current_gesture}", (30, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 0), 2)

    cv2.putText(frame, f"Stable: {stable_gesture}", (30, 80),
                cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

    cv2.imshow("Gesture Controlled WiZ Bulb", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# =====================================================
# CLEANUP
# =====================================================
cap.release()
cv2.destroyAllWindows()
loop.stop()