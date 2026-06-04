#Shadman Choudhury - Project 2 - GEDCOM Data

class Tag:
    def __init__(self, line, parent):
        self.parent = parent
        self.line = line
        components = line.split()
        if(len(components) == 0):
            return #skip empty lines
        arguments = ""
        tag = ""
        level = int(components[0])
        valid = None

        if(len(components) > 2):
            if(components[2] in ["INDI", "FAM"]): #specific case with INDI and FAM, the tags are arg 2
                tag = components[2]
                arguments = components[1]
                valid = True #valid location and argument
                if(len(components) > 3): #too many arguments, invalid
                    arguments += ' '.join(components[3:])
                    valid = False
            elif(components[1] == "INDI" or components[1] == "FAM"): #right tag, wrong arg for edge cases
                tag = components[1]
                arguments = ' '.join(components[2:])
                valid = False
        else:
            tag = components[1]
            arguments = ' '.join(components[2:])

        self.level = level
        self.tag = tag
        self.arguments = arguments
        if(valid == None):
            self._validate()
        self.validFlag = ""
        if(self.valid):
            self.validFlag = "Y"
        else:
            self.validFlag = "N"

    def _validate(self):
        components = self.arguments.split()
        if(len(components) > 1):
            if(self.tag == "NAME" or self.tag == "NOTE"): #any string works
                self.valid = self.level
            else: #Name, Note, Indi, Fam taken care of
                if(self.tag == "DATE"):
                    if(self.parent == None):
                        self.valid = False
                elif(self.tag in ["HEAD", "TRLR", "DIV", "MARR", "DEAT", "BIRT"]): #too many arguments
                    self.valid = False
        else:
            if(self.tag in ["HEAD", "TRLR"] and self.parent == None and self.level == 0): 
                self.valid = True #no parent for these cases and level is correct
            elif(tag in ["DIV", "MARR"] and self.parent.tag == "FAM" and self.level == 1):
                self.valid = True #parent is correct and level is correct
            elif(tag in ["DEAT", "BIRT"] and self.parent.tag == "INDI" and self.level == 1):
                self.valid = True #parent is correct and level is correct
            else:
                self.valid = False #something went wrong, either parent or level is wrong

    def print(self): #print lines
        print(f"--> {self.line}")
        print(f"<-- {self.level}|{self.tag}|{self.validFlag}|{self.arguments}")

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
        newTag = Tag(l, None) #to get level
        if(lastLevel != 0):
            tags.append(Tag(l, tags[index-1]))
        else:
            tags.append(Tag(l, None))
        index+=1
        tags[index-1].print()

main()