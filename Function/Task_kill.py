def  print_banner():
    banner = """
      ████████╗ █████╗ ███████╗██╗  ██╗██╗  ██╗██╗██╗     ██╗
      ╚══██╔══╝██╔══██╗██╔════╝██║ ██╔╝██║ ██╔╝██║██║     ██║
         ██║   ███████║███████╗█████╔╝ █████╔╝ ██║██║     ██║
         ██║   ██╔══██║╚════██║██╔═██╗ ██╔═██╗ ██║██║     ██║
         ██║   ██║  ██║███████║██║  ██╗██║  ██╗██║███████╗███████╗
         ╚═╝   ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝╚══════╝╚══════╝
  
  
        """
    print(banner)  
 
print_banner()     


###  send  /  receive  /  processing 
# for  killing  the  process  you  must  write  in  cmd((Task kill with cmd))  =====>>>
# Taskkill /f/ im (your soft (FOR EX vscode))*
#      OR 
#  Taskkill /f/ im (your soft).exe  
#Task kill with python  
import  subprocess
from colorama import Fore,Style,init
import time  
proc_name =  input("Enter  proc Name : ")
cmd = subprocess.getoutput(f'taskkill /F /IM "{proc_name}"*')
if  cmd  ==  "":
    print("Successfull")
    
elif "found" in cmd  :
    print("Proc not  found ")  
    
    
#  part  2  :  
       
import  subprocess
import platform 

from colorama import Fore,Style,init

import time
def kill(name):  
   os_name = platform.unmae()[0]
  
   if  os_name == "windows":
       cmd = subprocess.getoutput(f'taskkill /F /IM "{name}"*')
   else:  
       cmd = subprocess.getoutput(f'killall -9  "{name}"*')
            
    
   if  cmd  ==  "":
       print("Successfull")
        
   elif "found" in cmd  :
       print("Proc not  found ")  
    
kill("chrome")
    
    
     
    #def print_massege(msg):
     #   print(msg)  
        
    #print_massege("Hello")       
            