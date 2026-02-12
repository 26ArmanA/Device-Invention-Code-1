import requests
from requests import get
import pygame
import textwrap
import sys
sys.path.append("/home/lick/Documents/e-Paper/RaspberryPi_JetsonNano/python/lib")
import os
picdir = "/home/lick/Documents/e-Paper/RaspberryPi_JetsonNano/python/pic"
libdir = "/home/lick/Documents/e-Paper/RaspberryPi_JetsonNano/python/lib"
import logging
from waveshare_epd import epd3in7
import time
from PIL import Image,ImageDraw,ImageFont
import traceback
 
n = 0



while True:
    try:
        url = 'http://history.muffinlabs.com/date/07/25'
        one_day = get(url, verify=False).json()
        event = one_day['data']['Events'][n]['text']

        logging.basicConfig(level=logging.DEBUG)

        logging.info("Demo")

        epd = epd3in7.EPD()
        logging.info("init and Clear")
        epd.init(0)
        epd.Clear(0xFF, 0)

        font48 = ImageFont.truetype(os.path.join(picdir, 'Font.ttc'), 48)
        font36 = ImageFont.truetype(os.path.join(picdir, 'Font.ttc'), 36)
        font24 = ImageFont.truetype(os.path.join(picdir, 'Font.ttc'), 24)
        font18 = ImageFont.truetype(os.path.join(picdir, 'Font.ttc'), 18)
        logging.info("1. Drawing on the image...")

        Himage = Image.new('L', (epd.height, epd.width), 0xFF)
        draw = ImageDraw.Draw(Himage)

        # Wrap text
        wrapped_lines = textwrap.wrap(event, width=40)

        y_position = 10  # Start near top

        for line in wrapped_lines:
            draw.text((10, y_position), line, font=font24, fill=0)
            y_position += 30  # Adjust spacing for font size

        epd.display_4Gray(epd.getbuffer_4Gray(Himage))
        n += 1
        if n > 50:
            n -=49

        time.sleep(10)

    except IOError as e:
        logging.info(e)

    except KeyboardInterrupt:
        logging.info("ctrl + c:")
        epd3in7.epdconfig.module_exit()
        exit()
