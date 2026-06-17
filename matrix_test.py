from rgbmatrix import RGBMatrix, RGBMatrixOptions
import time

options = RGBMatrixOptions()
options.rows = 32
options.cols = 64
options.chain_length = 1
options.parallel = 1
options.hardware_mapping = "adafruit-hat"
options.gpio_slowdown = 2
options.brightness = 30
options.disable_hardware_pulsing = True

matrix = RGBMatrix(options=options)

for x in range(64):
    matrix.SetPixel(x, 0, 255, 0, 0)
    matrix.SetPixel(x, 31, 0, 255, 0)

for y in range(32):
    matrix.SetPixel(0, y, 0, 0, 255)
    matrix.SetPixel(63, y, 255, 255, 255)

time.sleep(10)
matrix.Clear()
