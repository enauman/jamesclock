from vfd import VFD
from utime import sleep_ms, sleep_us, ticks_ms
import random
grid_pins = [7,6,5,4,3,2]
segment_pins = [12,11,16,21,17,10,27,28,13,14,15,18,19,20,22,26]
display = VFD(grid_pins,segment_pins)
class Animations:
    def __init__(self):
        self.speed = 1000
        self.which_seg = 0
        self.last_tick = 0
        self.last_second = 0
        self.all_segments = [
            [0,1,0,0,0,0,0,1,0,1,0,1,0,0,0],
            [0,0,1,0,0,0,0,0,0,0,0,0,0,0,0],
            [1,1,0,0,0,0,0,0,0,0,1,0,1,0,0],
            [0,0,0,0,1,1,0,1,0,0,0,0,0,0,0],
            [0,0,0,0,1,0,0,0,0,0,0,1,1,0,1],
            [1,1,0,0,0,1,0,0,0,1,0,0,0,0,1]
        ]

    def vhs(self):
        segs = [2,4,11,12,13,6]
        display.segment(5,3)
        display.segment(5,14)
        sleep_ms(5)
        display.segment(5,segs[self.which_seg],5)
        if ticks_ms() > self.last_tick:
            self.which_seg += 1
            self.last_tick = ticks_ms() + self.speed / 10
            if self.which_seg == len(segs):
                self.which_seg = 0

    def grids(self):
        for i in range(5,-1,-1):
            for j in range(len(display.segments)):
                display.segment(i,j)
            sleep_ms(500)
            display.set_off()

    def orange(self):
        display.segment(5,0)
        display.segment(5,3)
        display.segment(5,8)

    def top(self):
        delay = 4
        display.segment(5,0)
        display.segment(5,1)
        display.segment(5,8)
        display.segment(5,9)
        display.segment(5,10)
        sleep_ms(delay)
        display.set_off()
        display.segment(4,15)
        sleep_ms(delay)
        display.set_off()
        display.segment(3,15)
        sleep_ms(delay)
        display.set_off()
        display.segment(2,15)
        display.segment(2,14)
        sleep_ms(delay)
        display.set_off()
        display.segment(1,15)
        sleep_ms(delay)
        display.set_off()
        display.segment(0,15)
        display.segment(0,14)
        sleep_ms(delay)
        display.set_off()

    def random_segments(self,second):
        current_second = second

        if self.last_second != current_second:
            for (row_index,row) in enumerate(self.all_segments):
                for (col_index,col) in enumerate(row):
                    self.all_segments[row_index][col_index] = random.randint(0,1)

        self.last_second = current_second
        for i in range(6):
            for j in range(15):
                if self.all_segments[i][j] == 1:
                    display.segment(i,j)
            sleep_ms(3)
            display.set_off()
    def all_on(self):
        display.set_on()
