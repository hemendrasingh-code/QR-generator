import qrcode

data = input("Enter the text or URL: ").strip()
filename= input("Enter file name: ").strip()
name=filename+".jpg"


qr=qrcode.QRCode(box_size=10,border=4)   #qrcode is module,QRCode() is class inside the qrcode.qr is an object created from that class.
qr.add_data(data)                        #this like stores the user's text or URL inside the QR code.
image=qr.make_image(fill_color="white", back_color="black")  #now the qr object converts the stored data into an actual image.
image.save(name)                                         #save the image as a .png or .jpg file


print(f"QR code saved as {name}")