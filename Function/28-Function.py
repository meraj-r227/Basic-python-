##  Function 
#  The  first  CLASS  
#  def  ==  function  
#  def  your name  
def  print_banner():
     banner =  """
     
         █╗       ██████╗  ██████╗ ██████╗
         ██║     ██╔═══██╗██╔═══██╗██╔══██╗
         ██║     ██║   ██║██║   ██║██████╔╝    
         ██║     ██║   ██║██║   ██║██╔═══╝
         ███████╗╚██████╔╝╚██████╔╝██║
         ╚══════╝ ╚═════╝  ╚═════╝ ╚═╝                      
     
            ██╗   ██╗██████╗ ███╗   ██╗
            ██║   ██║██╔══██╗████╗  ██║
            ██║   ██║██████╔╝██╔██╗ ██║
            ╚██╗ ██╔╝██╔═══╝ ██║╚██╗██║
             ╚████╔╝ ██║     ██║ ╚████║
              ╚═══╝  ╚═╝     ╚═╝  ╚═══╝
     """
     print(banner)
     
     
     
print_banner()     



###  send  /  receive  /  processing 
import  subprocess
cmd =  subprocess.getoutput("")
# for  killing  the  process  you  must  write  in  cmd((Task kill with cmd))  =====>>>
# Taskkill /f/ im (your soft (FOR EX vscode))*
#      OR 
#  Taskkill /f/ im (your soft).exe  

#Task kill with python  
import  subprocess
proc_name =  input["Enter  proc Name : "]
cmd =  subprocess.getoutput(f"Taskkill /f/ im{proc_name}")