from rgbmatrix import RGBMatrix, RGBMatrixOptions
from PIL import Image
import time

options = RGBMatrixOptions()
options.rows = 32
options.cols = 64
options.chain_length = 1
options.parallel = 1
options.hardware_mapping = "adafruit-hat"
options.gpio_slowdown = 2
options.brightness = 100
options.disable_hardware_pulsing = True
options.drop_privileges = False

matrix = RGBMatrix(options=options)

image = Image.open("output/test_pattern.png").convert("RGB").resize((64, 32))
matrix.SetImage(image)

time.sleep(10)
matrix.Clear()
