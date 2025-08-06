import qrcode as qr
from PIL import Image

data = input("Enter anything to generate QR: ")
qrc = qr.QRCode(version=3,box_size=8,border=4)
qrc.add_data(data)
qrc.make(fit=True)
image = qrc.make_image(fill="Black",back_color="aqua")

image.save("qr_code.png")
Image.open("qr_code.png")
