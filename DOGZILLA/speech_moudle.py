# -- coding:utf-8 --
import serial
import time
from DOGZILLALib import DOGZILLA

g_dog = DOGZILLA()

ser = serial.Serial("/dev/ttyUSB0", 115200)

def void_write(void_data):
    void_data1 = int(void_data / 100) + 48
    void_data2 = int(void_data % 100 / 10) + 48
    void_data3 = int(void_data % 10) + 48
    cmd = [0x24, 0x41, void_data1, void_data2, void_data3, 0x23]
    ser.write(cmd)
    time.sleep(0.005)

def speech_read():
    count = ser.inWaiting()
    if count:
        speech_data = ser.read(count)
        speech_data1 = int(str(speech_data)[4:5])
        speech_data2 = int(str(speech_data)[5:6])
        speech_data3 = int(str(speech_data)[6:7])
        ser.flushInput()
        time.sleep(0.005)
        return int(speech_data1 * 100 + speech_data2 * 10 + speech_data3)
    else:
        return 999

if ser.isOpen():
    print("Speech Serial Opened! Baudrate=115200")
else:
    print("Speech Serial Open Failed!")

voice_to_action = {
    0x4: "Forward",  # Avanzar
    0x5: "Backward",  # Retroceder
    0x2: "Stop",  # Detener
    0x6: "Left",  # Izquierda
    0x7: "Right",  # Derecha
    95: "Comand A",  # Girar en un cuadrado
    96: "Comand B",  # circulo
}

def execute_action(action):
    if action == "Stop":
        g_dog.stop()
    elif action == "Forward":
        g_dog.stop()
        g_dog.forward(20)
    elif action == "Backward":
        g_dog.stop()
        g_dog.back(20)
    elif action == "Left":
        g_dog.stop()
        g_dog.left(18)
    elif action == "Right":
        g_dog.stop()
        g_dog.right(18)
    elif action == "Comand B":
        g_dog.stop()
        g_dog.turnleft(70)
    elif action == "Comand A":
        g_dog.stop()
        print("Executing action")
        n= True
        for _ in range(1):
            g_dog.stop()
            g_dog.forward(70)  
            time.sleep(5)
            g_dog.stop()
            time.sleep(1.5)
            #
            g_dog.stop()
            g_dog.right(18) 
            time.sleep(5)
            g_dog.stop()
            time.sleep(1.5)
            #
            g_dog.stop()
            g_dog.back(30)
            time.sleep(5)
            g_dog.stop()
            time.sleep(1.5)
            #
            g_dog.stop()
            g_dog.left(18)
            time.sleep(5)
            g_dog.stop()
            time.sleep(1.5)
        g_dog.stop()
        print("completed")

try:
    while True:
        speech_r = speech_read()
        if speech_r != 999 and speech_r in voice_to_action:
            action = voice_to_action[speech_r]
            print(f"Voice command recognized: {action}")
            execute_action(action)
except KeyboardInterrupt:
    ser.close()
    print("Speech recognition stopped and serial port closed!")