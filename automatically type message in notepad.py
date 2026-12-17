
import pyautogui as pg
import time

pg.hotkey('win', 'r')
time.sleep(1)

pg.write('notepad')
pg.press('enter')
time.sleep(2)

pg.write('Hello, this is an automated message from PyAutoGUI!\n'
         'No keyboard needed.\n'
         'This should be typed in the Notepad window.\n',
         interval=0.05)

print('Message typed successfully!')
