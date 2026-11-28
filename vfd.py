from machine import Pin
from utime import sleep_ms, sleep_us, ticks_ms
class VFD:
    def __init__(self, grid_pins, seg_pins):
        self.grids = []
        self.segments = []
        self.is_off = False
        self.last_change = 0
        self.last_tick = 0
        self.which_ticker = 0
        self.which_ticker_offset = 0
        self.message_segment = 0
        self.max_message_length = 5 # set max length of display digits
        self.message_speed = 200
        self.scrolling = False
        self.numbers = [
            [0, 0, 0, 0, 0, 0, 1, 1],#0    
            [1, 0, 0, 1, 1, 1, 1, 1],#1
            [0, 0, 1, 0, 0, 1, 0, 0],#2
            [0, 0, 0, 0, 1, 1, 0, 0],#3
            [1, 0, 0, 1, 1, 0, 0, 0],#4
            [0, 1, 0, 0, 1, 0, 0, 0],#5
            [0, 1, 0, 0, 0, 0, 0, 0],#6
            [0, 0, 0, 1, 1, 1, 1, 1],#7
            [0, 0, 0, 0, 0, 0, 0, 0],#8
            [0, 0, 0, 0, 1, 0, 0, 0]#9
        ]
        self.alphanumeric = [
            [1, 1, 1, 0, 0, 1, 0, 1, 1, 1, 1, 1, 1, 0], #a
            [1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1], #b
            [1, 1, 1, 0, 0, 1, 0, 0, 1, 1, 1, 1, 1, 1], #c
            [1, 0, 0, 0, 0, 1, 0, 0, 1, 1, 1, 1, 1, 1], #d
            [1, 1, 1, 0, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1], #e
            [0, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1], #f
            [0, 0, 0, 0, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1], #g
            [1, 1, 0, 1, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1], #h
            [1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1], #i
            [1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], #j
            [1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 0, 1, 1, 0], #k
            [1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], #l
            [1, 1, 0, 1, 0, 1, 0, 0, 1, 1, 1, 1, 0, 1], #m
            [1, 1, 0, 1, 0, 1, 0, 0, 1, 1, 1, 1, 1, 1], #n
            [1, 1, 0, 0, 0, 1, 0, 0, 1, 1, 1, 1, 1, 1], #o
            [0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1], #p
            [1, 1, 0, 0, 0, 1, 0, 0, 1, 1, 1, 0, 1, 1], #q
            [1, 1, 1, 1, 0, 1, 0, 0, 1, 1, 1, 1, 1, 1], #r
            [0, 1, 0, 0, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1], #s
            [1, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1], #t
            [1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1], #u
            [1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1, 1], #v
            [1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1, 0], #w
            [1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 0, 1, 0], #x
            [1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0], #y
            [1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1], #z
            [0, 0, 0, 1, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1], #A
            [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1], #B
            [0, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1], #C
            [0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1], #D
            [0, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1], #E
            [0, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1], #F
            [0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1], #G
            [1, 0, 0, 1, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1], #H
            [0, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 0, 1], #I
            [1, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1], #J
            [1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 0, 1, 1, 0], #K
            [1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1], #L
            [1, 0, 0, 1, 0, 0, 1, 1, 0, 1, 0, 1, 1, 1], #M
            [1, 0, 0, 1, 0, 0, 1, 1, 0, 1, 1, 1, 1, 0], #N
            [0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1], #O
            [0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1], #P
            [0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 0, 1, 1], #Q
            [0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 1, 1, 1, 0], #R
            [0, 1, 0, 0, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1], #S
            [0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 0, 1], #T
            [1, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1], #U
            [1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 0, 0, 1, 1], #V
            [1, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 1], #W
            [1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 0, 1, 0], #X
            [1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1], #Y
            [0, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0], #Z
            [0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1], #0
            [1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], #1
            [0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 1, 1, 1, 1], #2
            [0, 0, 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1], #3
            [1, 0, 0, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1], #4
            [0, 1, 0, 0, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1], #5
            [0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1], #6
            [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1], #7
            [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1], #8
            [0, 0, 0, 0, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1], #9
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], # space
            [1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1], # -
            [1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1], # '
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1], # .
            [0, 0, 1, 1, 0, 1, 0, 0, 1, 1, 1, 1, 1, 1], # ?
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1], # ,
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 0, 1] # !
        ]
        # assign LED object pins
        for grid in grid_pins:
            self.grids.append(Pin(grid, Pin.OUT))
        for segment in seg_pins:
            self.segments.append(Pin(segment, Pin.OUT))
        
        self.set_off()

    def set_off(self, duration=None):
        if duration is None:
            for grid in self.grids:
                grid.on()
            for seg in self.segments:
                seg.on()
        else:
            for grid in self.grids:
                grid.on()
            for seg in self.segments:
                seg.on()
            sleep_ms(duration)
            for grid in self.grids:
                grid.off()
            for seg in self.segments:
                seg.off()

    def set_on(self, duration=None):
        if duration is None:
            for grid in self.grids:
                grid.off()
            for seg in self.segments:
                seg.off()
        else:
            for grid in self.grids:
                grid.off()
            for seg in self.segments:
                seg.off()
            sleep_ms(duration)
            for grid in self.grids:
                grid.on()
            for seg in self.segments:
                seg.on()

    def blink(self, speed, duration):
        start_time = ticks_ms()
        self.last_change = ticks_ms()
        self.scrolling = True
        while self.scrolling:
            if self.is_off:
                self.set_off()
            else:
                self.set_on()
            if ticks_ms() > self.last_change:
                self.is_off = not self.is_off
                self.last_change = ticks_ms() + speed
            if ticks_ms() > start_time + duration:
                self.scrolling = False

    def get_scrolling(self):
        return self.scrolling

    def segment(self, grid, seg, duration=None):
        if duration == None:
            self.grids[grid].off()
            self.segments[seg].off()
        else:
            self.set_off()
            self.grids[grid].off()
            self.segments[seg].off()
            sleep_ms(duration)
            self.grids[grid].on()
            self.segments[seg].on()

    def number(self, grid, number):
        self.grids[grid].off()
        for (val,seg) in enumerate(self.numbers[number]):
            if seg == 0:
                self.segments[val].off()
            else:
                self.segments[val].on()
        sleep_ms(4)
        self.set_off()

    def colon(self):
        self.segment(1, 14,3)

    def multi_digit_number(self, number):
        if number < 0: number = 0
        split_num = str(number) #split digits into str to get separate elemts
        self.set_off()
        if len(split_num) == 1:
            self.number(0, number)
        elif len(split_num) == 2:
            self.number(0, int(split_num[1])) #cast str digit back to int
            self.number(1, int(split_num[0]))
        elif len(split_num) == 3:
            self.number(0, int(split_num[2]))
            self.number(1, int(split_num[1]))
            self.number(2, int(split_num[0]))
        elif len(split_num) == 4:
            self.number(0, int(split_num[3]))
            self.number(1, int(split_num[2]))
            self.number(2, int(split_num[1]))
            self.number(3, int(split_num[0]))
        elif len(split_num) == 5:
            self.number(0, int(split_num[4]))
            self.number(1, int(split_num[3]))
            self.number(2, int(split_num[2]))
            self.number(3, int(split_num[1]))
            self.number(4, int(split_num[0]))
        elif len(split_num) == 6:
            self.number(0, int(split_num[5]))
            self.number(1, int(split_num[4]))
            self.number(2, int(split_num[3]))
            self.number(3, int(split_num[2]))
            self.number(4, int(split_num[1]))
            self.number(5, int(split_num[0]))

    def segments_offset(self, og_segments, offset):
        new_segments = og_segments[offset:]
        new_segments.extend(og_segments[:offset])
        return new_segments
        
    def ticker(self):
        segs = [2,4,11,12,13,6]
        self.segment(5,segs[self.which_ticker])
        sleep_ms(8)
        if ticks_ms() > self.last_tick:
            self.which_ticker += 1
            self.last_tick = ticks_ms() + 1000
            if self.which_ticker == len(segs):
                self.which_ticker = 0
        self.set_off()
    
    def message(self, text):
        # text = text.lower()
        for i in range(len(text)):
            self.letter(i, text[len(text)-i-1])

    def scrolling_message(self, text):
        max_length = self.max_message_length
        buffer = ""
        for i in range(max_length):
            buffer += " "
        self.scrolling = True
        while self.scrolling:
            new_text = buffer + text + buffer
            msg_length = len(new_text)
            if ticks_ms() > self.last_change:
                self.message_segment += 1
                self.last_change = ticks_ms() + self.message_speed
            if self.message_segment + max_length >= msg_length:
                self.scrolling = False
                self.message_segment = 0
            self.send_message_segment(new_text[self.message_segment:self.message_segment + max_length], max_length)

    def send_message_segment(self, message, max_length):
        # message = message.lower()
        for i in range(max_length):
            self.letter(i,message[max_length - 1 - i])

    def letter(self, grid, which_letter):
        self.set_off()
        for i in range(len(self.grids)):
            if i == grid:
                self.grids[i].off()
            else:
                self.grids[i].on()
        alpha_to_num = {
            'a': 0,
            'b': 1,
            'c': 2,
            'd': 3,
            'e': 4,
            'f': 5,
            'g': 6,
            'h': 7,
            'i': 8,
            'j': 9,
            'k': 10,
            'l': 11,
            'm': 12,
            'n': 13,
            'o': 14,
            'p': 15,
            'q': 16,
            'r': 17,
            's': 18,
            't': 19,
            'u': 20,
            'v': 21,
            'w': 22,
            'x': 23,
            'y': 24,
            'z': 25,
            'A': 26,
            'B': 27,
            'C': 28,
            'D': 29,
            'E': 30,
            'F': 31,
            'G': 32,
            'H': 33,
            'I': 34,
            'J': 35,
            'K': 36,
            'L': 37,
            'M': 38,
            "N": 39,
            'O': 40,
            'P': 41,
            'Q': 42,
            'R': 43,
            'S': 44,
            'T': 45,
            'U': 46,
            'V': 47,
            'W': 48,
            'X': 49,
            'Y': 50,
            'Z': 51,
            '0': 52,
            '1': 53,
            '2': 54,
            '3': 55,
            '4': 56,
            '5': 57,
            '6': 58,
            '7': 59,
            '8': 60,
            '9': 61,
            ' ': 62,
            '-': 63,
            "'": 64,
            '.': 65,
            '?': 66,
            ',': 67,
            '!': 68
        }
        for key, value in alpha_to_num.items():
            if which_letter == key:
                for (val,seg) in enumerate(self.alphanumeric[value]):
                    if seg == 0:
                        self.segments[val].off()
                    else:
                        self.segments[val].on()
        sleep_ms(5)

