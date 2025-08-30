import os
import csv
from datetime import datetime

import zipfile

def zip_csv_files(folder, zip_path):
    with zip.ZipFile(zip_path, 'w') as zipf:
        for filename in os.listdir(folder):
            if filename.endwith('.csv'):
                file_path = os.path.join(folder, filename)
                zipf.write(file_path,arcname=filename)
                
def format_date(date_str):
    #FFORM - DD/MM/YYYY TO DD-MM-YYYY
    try :
        # PARSING AS DD-MM-YYYY
        parsed_date = datetime.strptime(date_str,'%d-%m-%Y')
        
    except ValueError:
        try :
             # PARSING AS DD-MM-YYYY
            parsed_date = datetime.strptime(date_str,'%d-%m-%Y')
        except ValueError:
            # if no format matched return original string\
                return date_str
            
    formatted_date = parsed_date.strftime('%Y-%b-%d')
    return formatted_date 

             
            
    
def clean_Invalid_characters(input_str):
    # Remove character values who have ordinal value grater then 127
    # Ordinal value also means ASCII Value 
    
    
    return ''.join(char  for char in input_str if ord(char)<= 127)
    

def process_csv_file(input_path,output_path):
    with open(input_path,'r') as infile , open(output_path , 'w' , newline='') as outfile:
        
        reader = csv.DictReader(infile)
        writer = csv.DictWriter(outfile,fieldnames= reader.fieldnames)
        
        date_columns = [col for col in reader.fieldnames if 'date' in col.lower()]
        
        
        
        
        for row in reader:
            for key,value in row.items():
                row[key] = clean_Invalid_characters(str(value))
                
                for date_col in date_columns:
                    if date_col in row:
                        row[date_col] = format_date(row[date_col])
                        
            writer.writerow(row)
            
        print (f"{input_path} is Successfully Formatted and convert into {output_path}!!!")
        print()
        print("-------------------------------------------------------------------------------")
                
            

def process_data_folder(raw_path,cleaned_path):
    
    
    if not os.path.exists(raw_path):
        print(f"Error: {raw_path} Folder not found!!!!")
        
        
    if not os.path.exists(cleaned_path):
        os.mkdir(cleaned_path)
        print("Directory for cleaned data is successfully created")
        
    for filename in os.listdir(raw_path):
        if filename.endswith('.csv'):
            input_path = os.path.join(raw_path,filename)
            output_path = os.path.join(cleaned_path,filename)
            
            process_csv_file(input_path,output_path)
                           