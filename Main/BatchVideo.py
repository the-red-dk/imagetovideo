import os 
import subprocess

cwd = os.getcwd()


def Rename():
    
    startRange = 1
    counter = 1
    endRange = len(os.listdir(cwd))

    existing = []
    for i in range(startRange, endRange + 1):
        existing.append(f"{i}.jpg")

    # for i, files in enumerate(os.listdir(cwd)):

    for files in os.listdir(cwd):
        if files.endswith(".jpg"):
            
            if files in existing: 
                
                continue
            
            while f"{counter}.jpg" in os.listdir(cwd):
                counter += 1

            print("Existing files skipped.")
            
            newname = f"{counter}.jpg"        
            print("Renaming...")
            os.rename(files, newname)
            counter += 1

        else:
            print(f"{os.path.splitext(files)[1]} not supported, skipping...")
        
        
        
    print("Success")


def imgtovid(imginput, output):
    command = f"ffmpeg -loop 1 -i {imginput} -c:v libx264 -t 3 -n {output}"
    subprocess.run(command, shell=True)
  
  
def convert():
    for files in os.listdir(cwd):   
       if files.endswith(".jpg"):

            imginput = os.path.join(cwd, files)
            output = os.path.join(cwd, files.replace(".jpg", ".mp4"))
            
            imgtovid(imginput, output)
    
def main():
    Rename()
    convert()
    # imgtovid(imginput, output)    
    
    
if __name__ == "__main__":
    main()
    