import RPi.GPIO as GPIO
from time import sleep

GPIO.setmode(GPIO.BCM)

led1 = 22
led2 = 17

GPIO.setup(led1, GPIO.OUT)
GPIO.setup(led2, GPIO.OUT)

while True:
    GPIO.output(led1, True)
    GPIO.output(led2, False)
    print("LED1 ON")
    sleep(1)

    GPIO.output(led1, False)
    GPIO.output(led2, True)
    print("LED2 ON")
    sleep(1)
