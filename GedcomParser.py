#Shadman Choudhury - Project 2 - GEDCOM Data

class Tag:
    def __init__(self, line, index):
        self.index = index
        self.line = line
        components = line.split()
        arguments = []
        tag = ""
        
        level = components[0]
        if(len(components) > 2):
            if(components[1] == "NAME" or components[1] == "NOTE"):
                tag = components[1]
                arguments.append(components[2:])
                self.valid = True
            elif(components[1] == "INDI" or components[1] == "FAM"):
                tag = components[1]
                arguments.append(components[2:])
                self.valid = False
            elif(components[2] == "INDI" or components[2] == "FAM"):
                tag = components[2]
                arguments.append(components[1])
            else:
                tag = components[1]
                arguments.append(components[2:])
                if(tag in ["HEAD", "TRLR", "DIV", "MARR", "DEAT", "BIRT"]):
                    self.valid = False
                
        else:
            tag = components[1]
            if(tag in ["HEAD", "TRLR", "DIV", "MARR", "DEAT", "BIRT"]):
                 self.valid = True
            else:
                self.valid = False
            
        self.level = level
        self.tag = tag
        self.validFlag = ""
        if(self.valid):
            self.validFlag = "Y"
        else:
            self.validFlag = "N"
        self.arguments = arguments

    def print(self):
        print(f"{self.level}|{self.tag}|{self.validFlag}|{self.arguments}")

def main():
    filename = ""
    loop = True
    while loop == True:
        filename = input("Please Enter Filename: ")
        try:
            file = open(filename, "r")
            loop = False
        except FileNotFoundError:
            print("Error: File does not exist. Please try again.")
        except PermissionError:
            print("Error: File could not be read. Please try again.")
        except:
            print("Unknown Error, please try again.")
    tags = []
    index = 0
    for l in file:
        tags.append(Tag(l, index))
        index+=1
        tag[index-1].print()

main()