# edit and update with Thonny, VSCode doesn't sync time
from vfd import VFD
from animations import Animations
from machine import Pin,I2C
import urtc
import time
import random
import os
from utime import sleep_ms, sleep_us, ticks_ms
# change grid and segment pins to suit display circuit
grid_pins = [7,6,5,4,3,2]
segment_pins = [12,11,16,21,17,10,27,28,13,14,15,18,19,20,22,26]
display = VFD(grid_pins,segment_pins)
animate = Animations()
button1 = Pin(8, Pin.IN)
button2 = Pin(9, Pin.IN)
# Initialize RTC (connected to I2C)
i2c = I2C(0, scl=Pin(1), sda=Pin(0))
rtc = urtc.DS3231(i2c)
s = 0
state = 0
which_animation = 0
choosing = True
messages = ['How are u today?',
        'Love u',
        'Make a wish!']

def sync_rtc():
    # MUST USE THONNY not VSCODE
    # Set the current time using a specified time tuple
    # Time tuple: (year, month, day, day of week, hour, minute, seconds, milliseconds)
    # initial_time = (2026, 6, 26, 5, 10, 9, 0, 0)

    # Or get the local time from the system
    initial_time_tuple = time.localtime()  # tuple (microPython)
    initial_time_seconds = time.mktime(initial_time_tuple)  # local time in seconds

    # Convert to tuple compatible with the library
    initial_time = urtc.seconds2tuple(initial_time_seconds)

    # Sync the RTC
    rtc.datetime(initial_time)
# call this if sync needed (use Thonny)   
# sync_rtc()

def debug_time():
    print('Current date and time:')
    print('Year:', current_datetime.year)
    print('Month:', current_datetime.month)
    print('Day:', current_datetime.day)
    print('Hour:', current_datetime.hour)
    print('Minute:', current_datetime.minute)
    print('Second:', current_datetime.second)
    time.sleep(1)
# time vars
h = 0 
m = 0 
s = 0

def check_buttons():
    global state, last_reset
    if button1.value() == 1:
        state = 1
        time.sleep(0.25)
        last_reset = ticks_ms()
    elif button2.value() == 1:
        state = 2
        time.sleep(0.25)
        last_reset = ticks_ms()

def temp_in_f(temp):
    # Fahrenheit = (Celsius * 1.8) + 32
    return (temp * 1.8) + 32

def random_animation(which):
    global s
    if which == 0:
        animate.all_on()
    elif which == 1:
        animate.vhs()
    elif which == 2:
        animate.orange()
    elif which == 3:
        animate.top()
    elif which == 4:
        animate.random_segments(s)
    elif which == 5:
        animate.grids()
# this was only for recording which animation was begin chosen
# if left on memory will run out of space
def save_value(h,m,val):
    with open('saved.txt', 'a') as f:
        data = str(str(h)+':'+str(m)+' value:'+str(val))
        f.write(data)
        f.write('\n')
random.seed()
while True:
    # print(state)
    current_datetime = rtc.datetime()
    temperature = rtc.get_temperature()
    # debug_time()

    check_buttons()

    h = current_datetime.hour
    m = current_datetime.minute
    s = current_datetime.second
    string_time = ''
    # adjust 24 hr to 12 hr
    if h > 12:
        h -= 12
    # add 0 for single digit
    if m < 10:
        string_time = str(h) + '0' + str(m)
    else:
        string_time = str(h) + str(m)
    # time to display cast as multi-digit int
    display_time = int(string_time)

    if s == 59 and choosing:
    #if s % 10 == 0 and choosing: 
        which_animation = random.randint(0,5)
        # only uncomment for debugging
        # save_value(h,m,which_animation)
        choosing = False
    if s == 5:
        choosing = True
    if s < 5:
    #if s % 10 == 0:
        random_animation(which_animation)
    else:
        if state == 1:
            display.scrolling_message(random.choice(messages))
            if not display.scrolling:
                state = 0
        elif state == 2:
            display.multi_digit_number(round(temp_in_f(temperature)))
            display.segment(5,15,5)
            if ticks_ms() > last_reset + 4000:
                state = 0
        else:
            display.colon()
            display.multi_digit_number(display_time)
            display.ticker()
            
