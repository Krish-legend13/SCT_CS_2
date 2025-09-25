from PIL import Image

def mirror_image(img):
    return img.transpose(Image.FLIP_LEFT_RIGHT)

def encrypt_image(input_path, output_path, key):
    img = Image.open(input_path).convert("RGB")
    pixels = img.load()

    for x in range(img.width):
        for y in range(img.height):
            r, g, b = pixels[x, y]
            pixels[x, y] = ((r ^ key) % 256, (g ^ key) % 256, (b ^ key) % 256)

    mirrored = mirror_image(img)
    mirrored.save(output_path)

def decrypt_image(input_path, output_path, key):
    img = Image.open(input_path).convert("RGB")
    mirrored = mirror_image(img)
    pixels = mirrored.load()

    for x in range(mirrored.width):
        for y in range(mirrored.height):
            r, g, b = pixels[x, y]
            pixels[x, y] = ((r ^ key) % 256, (g ^ key) % 256, (b ^ key) % 256)

    mirrored.save(output_path)
