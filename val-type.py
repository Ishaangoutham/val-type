import os

#script name
script_name = os.path.basename(__file__)

#dictionary of basic magic bytes and their extension
d={
    "89 50 4E 47 0D 0A 1A 0A" : [".png"],
    "D0 CF 11 E0 A1 B1 1A E1" : [".doc",".xls",".ppt"],
    "50 4B 03 04" : [".docx",".xlsx",".pptx",".odp",".ods",".odt",".zip"],
    "25 50 44 46" : [".pdf"],
    "FF D8 FF" : [".jpg",".jpeg"],
}
#every file in that dir
files = os.listdir()
for i in files:
    if os.path.isfile(i) and not i.startswith(".") and i != script_name :
        try:
            with open(i,"rb") as f:
                mb=f.read(16).hex(" ")
                n,e = os.path.splitext(i)
                for j,k in d.items():
                    if mb.startswith(j.lower()):
                        if e.lower() not in k:
                            print("file:",i,"with extension",e,"does not match its signature")
                            print("the signature of the file shows that it could be:")
                            print(", ".join(k))
                        break
        except Exception as e :
            print("a problem occurred:",e)
        except KeyboardInterrupt:
            exit()
        