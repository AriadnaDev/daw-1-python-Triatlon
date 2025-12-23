#Proyecto 05: TRIATLÓN

#Importo el resto de documentos
import clases
import funciones

#Importo los módulos que voy a utilizar
import os
import colorama
from colorama import * 
import random

#Inicializo el programa

os.system("cls")
colorama.init(autoreset=True)

#Función con el menú principal--------------------------------------------------------------------------------------------------------------------------

#Portada
funciones.mostrar_portada()

def menu():

    evento = clases.Evento()
    
    #Participantes predeterminados
    participante1 = clases.Participante("12345678a", "Laura", "Martínez", True, 1)
    participante1.tiempos = {"natación": "00:25:30", "ciclismo": "01:10:15", "carrera": "00:40:45"}
    participante2 = clases.Participante("87654321b", "Carlos", "Gómez", False, 2)
    participante2.tiempos = {"natación": "00:30:10", "ciclismo": "01:05:00", "carrera": "00:42:00"}
    participante3 = clases.Participante("11223344c", "Ana", "López", True, 3)
    participante3.tiempos = {"natación": "00:22:45", "ciclismo": "01:15:20", "carrera": "00:38:10"}
    participante4 = clases.Participante("54678345D", "Homero", "Moreno", False, 4)
    participante4.tiempos =  {"natación": "00:30:50", "ciclismo": "01:04:01", "carrera": "00:41:35"}
    evento.participantes.extend([participante1, participante2, participante3, participante4])

    while True:
        os.system("cls")
        
        print(f"\n\n{Back.BLUE}{Fore.WHITE}{Style.BRIGHT} TRIATLÓN LAS 3 COLINAS {Style.RESET_ALL}\n")
        
        print(f"{Style.BRIGHT}1.{Style.RESET_ALL} Información del evento")
        print(f"{Style.BRIGHT}2.{Style.RESET_ALL} Gestión de participantes")
        print(f"{Style.BRIGHT}3.{Style.RESET_ALL} Gestión del evento")
        print(f"{Style.BRIGHT}4.{Style.RESET_ALL} Salir\n")
        
        opcion_menu = input(f"{Fore.BLUE}Seleccione una opción:{Style.RESET_ALL} ")

        # 1. Información
        if opcion_menu == "1":
            os.system("cls")
            print(f"\n{Back.BLUE}{Fore.WHITE}{Style.BRIGHT} INFORMACIÓN DEL EVENTO {Style.RESET_ALL}\n")
            funciones.informacion()
            input(f"\n{Fore.BLUE}Presione ENTER para continuar...{Style.RESET_ALL}")
            os.system("cls")

        # 2. Participantes
        elif opcion_menu == "2":
            while True:
                os.system("cls")
                print(f"\n{Back.BLUE}{Fore.WHITE}{Style.BRIGHT} GESTIÓN DE PARTICIPANTES {Style.RESET_ALL}\n")
                
                print(f"{Style.BRIGHT}1.{Style.RESET_ALL} Inscripción")
                print(f"{Style.BRIGHT}2.{Style.RESET_ALL} Listado")
                print(f"{Style.BRIGHT}3.{Style.RESET_ALL} Modificar")
                print(f"{Style.BRIGHT}4.{Style.RESET_ALL} Eliminar")
                print(f"{Style.BRIGHT}5.{Style.RESET_ALL} Volver\n")
                
                opcion = input(f"{Fore.BLUE}Seleccione opción:{Style.RESET_ALL} ")

                if opcion == "1":
                    evento.agregar_participante()

                elif opcion == "2":
                    evento.mostrar_todos()
                    input(f"\n{Fore.BLUE}Presione ENTER para continuar...{Style.RESET_ALL}")
                    os.system("cls")

                elif opcion == "3":
                    evento.modificar_participante()
                    input(f"\n{Fore.BLUE}Presione ENTER para continuar...{Style.RESET_ALL}")

                elif opcion == "4":
                    dni = input("DNI del participante a eliminar: ")
                    evento.eliminar_participantes(dni)
                    input(f"\n{Fore.BLUE}Presione ENTER para continuar...{Style.RESET_ALL}")

                elif opcion == "5":
                    break

                else:
                    print(f"{Fore.RED}Opción no válida{Style.RESET_ALL}")
                    input()
        
        # 3. Evento
        elif opcion_menu == "3":
            while True:
                os.system("cls")
                print(f"\n{Back.BLUE}{Fore.WHITE}{Style.BRIGHT} GESTIÓN DEL EVENTO {Style.RESET_ALL}\n")
                
                print(f"{Style.BRIGHT}1.{Style.RESET_ALL} Registrar tiempos")
                print(f"{Style.BRIGHT}2.{Style.RESET_ALL} Ver resultados")
                print(f"{Style.BRIGHT}3.{Style.RESET_ALL} Modificar tiempos")
                print(f"{Style.BRIGHT}4.{Style.RESET_ALL} Estadísticas")
                print(f"{Style.BRIGHT}5.{Style.RESET_ALL} Volver\n")
                
                opcion = input(f"{Fore.BLUE}Seleccione opción:{Style.RESET_ALL} ")

                if opcion == "1":
                    evento.agregar_tiempo()

                elif opcion == "2":
                    evento.ver_resultados()
                    input(f"\n{Fore.BLUE}Presione ENTER para continuar...{Style.RESET_ALL}")
                    os.system("cls")

                elif opcion == "3":
                    evento.modificar_tiempo()
                    input(f"\n{Fore.BLUE}Presione ENTER para continuar...{Style.RESET_ALL}")
                    os.system("cls")

                elif opcion == "4":
                    evento.mostrar_estadisticas()
                    input(f"\n{Fore.BLUE}Presione ENTER para continuar...{Style.RESET_ALL}")
                    os.system("cls")

                elif opcion == "5":
                    break

                else:
                    print(f"{Fore.RED}Opción no válida{Style.RESET_ALL}")
                    input()

        elif opcion_menu == "4":
            print(f"\n{Fore.BLUE}{Style.BRIGHT}Gracias por usar el sistema{Style.RESET_ALL}")
            break

        else:
            print(f"{Fore.RED}Opción no válida{Style.RESET_ALL}")
            input()
            
menu()


input()