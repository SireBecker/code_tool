#number -> UTF - 8

def esing(binary):
    pass
    if isinstance(binary,int) == True:
        if binary <=0x10FFFF:
            try:
                binary = chr(binary)
            except Exception as e:
                print(e)
                return
            return binary
    elif isinstance(binary,str) == True:
        try:
            binary = chr(int(binary))
        except Exception as a:
            print(a)
            return
        return binary
    else:
        raise Exception("type ERROR")  
    
def incode():
    pass
    