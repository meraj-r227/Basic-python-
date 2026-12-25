import  requests
import ipapi
from colorama import Fore,Style,init
import time  
# counect  your  internet  
# WE can  make  Terminal baner 

BANNER = """ 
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
print(Fore.GREEN+str(BANNER))
while True: 
    print_banner()
    opt_list = """[1] hi 
[2] hello 
[3] Good  afternon     """

    print(opt_list)
    opt = input("Enter  your  number :")
    if  opt == "1":
        http = requests.get("http://api.ipify.org").text
        cou =ipapi.location(http)['country']
        if cou =="IR":
            exit(Fore.RED+str("Pleas Turn on VPN"))
        print(Fore.GREEN+str("hi"))
        
    elif opt  =="2":
         http = requests.get("http://api.ipify.org").text
         cou =ipapi.location(http)['country'] 
         if cou =="IR":
                    exit(Fore.RED+str("Pleas Turn on VPN"))
         print(Fore.GREEN+str("hello"))
        
    elif opt =="3":
        http = requests.get("http://api.ipify.org").text
        cou =ipapi.location(http)['country']
        if cou =="IR":
                    exit(Fore.RED+str("Pleas Turn on VPN"))
        print(Fore.GREEN+str("Good afternon"))  
          