import os
import ssl
import smtplib
from email.message import EmailMessage
from pathlib import Path 
from Data_cleaner import zip_csv_files

email_sender = 'nadamanemanu123@gmail.com'
email_password = 'zqbsvgotqjkyqcax'
em = EmailMessage()
email_receiver = ['rutujaahire49@gmail.com',
                  'kaurbhupinderrattu@gmail.com',
                  'meghshamjambhulkar@gmail.com',
                  'dj1034458@gmail.com',
                  'varshathopte71@gmail.com',
                  'vijyaswami25202@gmail.com']

folder_path = './cleaned_data'
zip_file_path = 'cleaned-csv_container.zip'

def send_email_with_attachment(zip_mode = True):#default parameter
    
    em['From'] = email_sender
    em['To'] = ", ".join(email_receiver)
    
    if zip_mode == True:
        zip_csv_files(folder_path, zip_file_path)
        em['Subject'] = "Cleaned csv files converted into zip file"
        body = """
               Hello ,
                    Here are All csv files merged into a zip file
                
                Thank You     
               """    
        em.set_content(body)
        with open(zip_file_path, 'rb')as file:
            em.add_attachment(
                file.read(),
                maintype = 'application',
                subtype = 'zip',
                filename = Path(zip_file_path).name
            )
    else:
         em['Subject'] = "Cleaned csv files converted into zip file"
         body = """
               Hello ,
                    Here are All csv files 
                
                Thank You     
               """    
    em.set_content(body)
    for filename in os.listdir(folder_path):
        if filename.endswith('.csv'):
            file_path = os.path.join(folder_path,filename)
            with open(zip_file_path, 'rb')as file:
                em.add_attachment(
                file.read(),
                maintype = 'application',
                subtype = 'zip',
                filename = filename
            )

    context = ssl.create_default_context()
    with smtplib.SMTP_SSL('smtp.gmail.com', 465 , context=context) as smtp:
        smtp.login(email_sender, email_receiver)
        smtp.send_message(em)
        print("Email. with attachement sent successfuly! ")
        print("To users")
        for user in email_receiver:
            print(user)