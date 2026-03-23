import os #for device drivers
import shutil #for input and output
#path to organize
path_to_organize = "C:/Users/LENOVO/Downloads"
#define all filetypes
file_types = {
    "Images": [".jpg",".jpeg",".png",".gif",".bmp"],
    "Documents":[".pdf",".doc",".docx",".ppt",".pptx"],
    "Videos":[".mp4",".mov",".avi",".wmv"],
    "Archives":[".zip",".tar",".tar.gz",".tar.bz"],
    "Music":[".mp3",".m4a",".flac"]
}
#loop through my path where I need to organize and list them
for filename in os.listdir(path_to_organize):
    print(filename)
    file_path = os.path.join(path_to_organize,filename)
    print(file_path)
    if os.path.isdir(file_path):
        continue

    #check for each file extension and then move to respective created folders
    moved = False
    for folder, extension in file_types.items():
        if filename.lower().endswith(tuple(extension)):
            folder_path = os.path.join(path_to_organize,folder)
            #if there is no folder then create
            if not os.path.exists(folder_path):
                os.makedirs(folder_path)

            #move the files to folder
            shutil.move(file_path,folder_path)
            moved = True
            break
    if not moved:
        others_path = os.path.join(path_to_organize,"other_files")
        if not os.path.exists(others_path):
            os.makedirs(others_path)
        shutil.move(file_path,others_path)
    print("files moved successfully")

