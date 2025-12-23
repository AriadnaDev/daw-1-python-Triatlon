#FUNCIONES DEL PROYECTO 05: TRIATLÓN


import os
import colorama
from colorama import *

colorama.init(autoreset=True)

os.system("cls")

def informacion():
    os.system("cls")
    
    print(Fore.LIGHTMAGENTA_EX +'''
          
        █████ ██████   █████ ███████████    ███████    ███████████   ██████   ██████   █████████     █████████  █████    ███████    ██████   █████
       ░░███ ░░██████ ░░███ ░░███░░░░░░█  ███░░░░░███ ░░███░░░░░███ ░░██████ ██████   ███░░░░░███   ███░░░░░███░░███   ███░░░░░███ ░░██████ ░░███ 
        ░███  ░███░███ ░███  ░███   █ ░  ███     ░░███ ░███    ░███  ░███░█████░███  ░███    ░███  ███     ░░░  ░███  ███     ░░███ ░███░███ ░███ 
        ░███  ░███░░███░███  ░███████   ░███      ░███ ░██████████   ░███░░███ ░███  ░███████████ ░███          ░███ ░███      ░███ ░███░░███░███ 
        ░███  ░███ ░░██████  ░███░░░█   ░███      ░███ ░███░░░░░███  ░███ ░░░  ░███  ░███░░░░░███ ░███          ░███ ░███      ░███ ░███ ░░██████ 
        ░███  ░███  ░░█████  ░███  ░    ░░███     ███  ░███    ░███  ░███      ░███  ░███    ░███ ░░███     ███ ░███ ░░███     ███  ░███  ░░█████ 
        █████ █████  ░░█████ █████       ░░░███████░   █████   █████ █████     █████ █████   █████ ░░█████████  █████ ░░░███████░   █████  ░░█████
        ░░░░░ ░░░░░    ░░░░░ ░░░░░          ░░░░░░░    ░░░░░   ░░░░░ ░░░░░     ░░░░░ ░░░░░   ░░░░░   ░░░░░░░░░  ░░░░░    ░░░░░░░    ░░░░░   ░░░░░                
          ''')
  
    print(Fore.WHITE + '''El triatlón es un deporte de resistencia que combina natación, ciclismo y carrera a pie, realizados en ese orden y sin pausas entre ellos''')
          
    print(Fore.WHITE + "\nEn nuestro triatlón ********** las distancias son de: natación: 750 m, ciclismo: 20 km, carrera: 5 km")
    
    print(Fore.LIGHTMAGENTA_EX+ ''' \n\nReglas básicas: \n''' + Fore.WHITE + '''
        -> Se necesita licencia (federativa o de un día).

        -> El dorsal debe ser visible (no se usa en natación).

        -> El torso debe estar cubierto excepto en la natación.

        -> Neopreno permitido según temperatura del agua.

        -> Casco obligatorio en ciclismo.

        -> Normas de drafting: mantener distancia con otros ciclistas salvo al adelantar.''')
    
def mostrar_portada():
    os.system("cls")
    
    print(Fore.MAGENTA + '''
     ███████████                                                   
    ░█░░░███░░░█                                                   
    ░   ░███  ░  ████████   ██████   █████                         
        ░███    ░░███░░███ ███░░███ ███░░                          
        ░███     ░███ ░░░ ░███████ ░░█████                         
        ░███     ░███     ░███░░░   ░░░░███                        
        █████    █████    ░░██████  ██████                         
       ░░░░░    ░░░░░      ░░░░░░  ░░░░░░                          
                                                                                                                            
                                                                
       █████████           ████   ███                              
      ███░░░░░███         ░░███  ░░░                               
     ███     ░░░   ██████  ░███  ████  ████████    ██████    █████ 
    ░███          ███░░███ ░███ ░░███ ░░███░░███  ░░░░░███  ███░░  
    ░███         ░███ ░███ ░███  ░███  ░███ ░███   ███████ ░░█████ 
    ░░███     ███░███ ░███ ░███  ░███  ░███ ░███  ███░░███  ░░░░███
     ░░█████████ ░░██████  █████ █████ ████ █████░░████████ ██████ 
      ░░░░░░░░░   ░░░░░░  ░░░░░ ░░░░░ ░░░░ ░░░░░  ░░░░░░░░ ░░░░░░   ''')

    # Montañas más detalladas
    colina = [
        "     /\\       ",
        "    /  \\      ",
        "   /    \\     ",
        "  /      \\    ",
        " /        \\   ",
        "/__________\\  "
    ]
    
    print(f"\n{Fore.CYAN}{colina[0]}{Fore.GREEN}{colina[0]}{Fore.YELLOW}{colina[0]}")
    print(f"{Fore.CYAN}{colina[1]}{Fore.GREEN}{colina[1]}{Fore.YELLOW}{colina[1]}")
    print(f"{Fore.CYAN}{colina[2]}{Fore.GREEN}{colina[2]}{Fore.YELLOW}{colina[2]}")
    print(f"{Fore.CYAN}{colina[3]}{Fore.GREEN}{colina[3]}{Fore.YELLOW}{colina[3]}")
    print(f"{Fore.CYAN}{colina[4]}{Fore.GREEN}{colina[4]}{Fore.YELLOW}{colina[4]}")
    print(f"{Fore.CYAN}{colina[5]}{Fore.GREEN}{colina[5]}{Fore.YELLOW}{colina[5]}{Style.RESET_ALL}")
    
    # Información del evento
    print(f"\n{Fore.WHITE}{Back.BLUE}{Style.BRIGHT}  EVENTO DEPORTIVO ANUAL - EDICIÓN 2025          {Style.RESET_ALL}")
    print(f"\n{Fore.WHITE}Organizado por: {Style.BRIGHT}Federación Andaluza de Triatlón{Style.RESET_ALL}")
    print(f"--------------------------------------------------{Style.RESET_ALL}")
    
    input(f"\n{Fore.BLUE} Pulsa ENTER para comenzar {Style.RESET_ALL} ")
    os.system("cls")

            
    
    