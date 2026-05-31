import smtplib

email = input("sender email: ")
reciver_email = input ("RECIVER EMAIL : ")
subject = input("subject: ")
message =input("message: ")
text = f"subject :{subject}\n \n {message}"
server = smtplib.SMTP("smtp.gamil.com",587)
server.starttls()
server.login(email,)