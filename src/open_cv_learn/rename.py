import os

i=1

for filename in sorted(os.listdir(os.path.join(os.getcwd(),"images"))):
    
    old_path=os.path.join(os.getcwd(),"images",filename)
    file,ext=os.path.splitext(filename)
    new_filename="image"+str(i)+ext
    new_path=os.path.join(os.getcwd(),"images",new_filename)
    os.rename(old_path,new_path)
    i+=1