from rgbmatrix import RGBMatrix, RGBMatrixOptions
from PIL import Image
import time

image = Image.open("output/featured_preview.png").convert("RGB")
image = image.resize((64, 32))

options = RGBMatrixOptions()
options.rows = 32
options.cols = 64
options.chain_length = 1
options.parallel = 1
options.hardware_mapping = "adafruit-hat"
options.gpio_slowdown = 2
options.brightness = 100
options.disable_hardware_pulsing = True

matrix = RGBMatrix(options=options)
matrix.SetImage(image)

time.sleep(300)
matrix.Clear()
