#create a qr code 
import qrcode
qr = qrcode.make("")
qr.save("my_qrcode.png")
print("qr code created succesfully")