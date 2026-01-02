
# Simple Image Encryption using Pixel Manipulation (Educational)
from PIL import Image

def encrypt_image(input_path, output_path, key=10):
    img = Image.open(input_path)
    pixels = img.load()
    for i in range(img.width):
        for j in range(img.height):
            r, g, b = pixels[i, j]
            pixels[i, j] = ((r+key)%256, (g+key)%256, (b+key)%256)
    img.save(output_path)

def decrypt_image(input_path, output_path, key=10):
    img = Image.open(input_path)
    pixels = img.load()
    for i in range(img.width):
        for j in range(img.height):
            r, g, b = pixels[i, j]
            pixels[i, j] = ((r-key)%256, (g-key)%256, (b-key)%256)
    img.save(output_path)

if __name__ == "__main__":
    print("Use encrypt_image() and decrypt_image() with your own images.")
