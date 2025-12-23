#CLASES DEL PROYECTO 05: TRIATLÓN


#Importo los módulos que voy a utilizar

import os
from colorama import * 
import random
from tabulate import tabulate

init(autoreset=True)
class Participante:
    
    def __init__(self, dni, nombre, apellidos, federado, dorsal):
        self.dni = dni
        self.nombre = nombre
        self.apellidos = apellidos 
        self.federado = federado
        self.dorsal = dorsal
        self.tiempos = {"natación": None, "ciclismo": None, "carrera": None}
        
    def mostrar(self):
        print(f"{Fore.YELLOW}DNI:{Style.RESET_ALL} {self.dni}")
        print(f"{Fore.YELLOW}Nombre:{Style.RESET_ALL} {self.nombre}")
        print(f"{Fore.YELLOW}Apellidos:{Style.RESET_ALL} {self.apellidos}")
        print(f"{Fore.YELLOW}Federado:{Style.RESET_ALL} {'Sí' if self.federado else 'No'}")
        print(f"{Fore.YELLOW}Dorsal:{Style.RESET_ALL} {self.dorsal}")
        print("-" * 30)

class Evento:
    def __init__(self):
        self.participantes = []

    def agregar_participante(self):
        os.system("cls")
        print(f"{Back.BLUE}{Fore.WHITE}{Style.BRIGHT} REGISTRO DE PARTICIPANTE {Style.RESET_ALL}\n")

        # Validar DNI
        while True:
            dni = input(f"{Fore.CYAN}DNI (formato 12345678A):{Style.RESET_ALL} ").strip().upper()
            if len(dni) == 9 and dni[:8].isdigit() and dni[8].isalpha():
                break
            else:
                print(f"{Fore.RED}DNI no válido. Debe tener 8 números y una letra.{Style.RESET_ALL}")
                input()
                os.system("cls")
        
        # Validar nombre
        while True:
            nombre = input(f"{Fore.CYAN}Nombre:{Style.RESET_ALL} ").strip()
            if nombre.replace(" ", "").isalpha():
                break
            else:
                print(f"{Fore.RED}El nombre solo debe contener letras.{Style.RESET_ALL}")
                input()
                os.system("cls")
        
        # Validar apellidos
        while True:
            apellidos = input(f"{Fore.CYAN}Apellidos:{Style.RESET_ALL} ").strip()
            if apellidos.replace(" ", "").isalpha():
                break
            else:
                print(f"{Fore.RED}Los apellidos solo deben contener letras.{Style.RESET_ALL}")
                input()
                os.system("cls")
        
        # Mostrar información sobre federado
        print(f"\n{Back.GREEN}{Fore.WHITE} VENTAJAS DE ESTAR FEDERADO {Style.RESET_ALL}")
        print(f"{Fore.GREEN}-> Incluye seguros de accidente y responsabilidad civil.")
        print("-> Descuentos en inscripciones, prioridad en campeonatos, etc.")
        print(f"-> Acceso a reconocimientos médicos, beneficios y más.{Style.RESET_ALL}\n")
        
        # Validar federado
        while True:
            federado = input(f"{Fore.CYAN}¿Forma parte de algún club federado? (Sí, No):{Style.RESET_ALL} ").strip().lower()
            if federado in ["sí", "si", "no"]:
                federado_bool = federado.startswith("s")
                break
            else:
                print(f"{Fore.RED}Por favor, responde solo con 'Sí' o 'No'.{Style.RESET_ALL}")
                input()
                os.system("cls")

        # Asignar dorsal secuencial
        dorsales_existentes = [p.dorsal for p in self.participantes]
        nuevo_dorsal = 1
        while nuevo_dorsal in dorsales_existentes:
            nuevo_dorsal += 1
        
        print(f"\n{Fore.YELLOW}Su dorsal para la carrera es:{Style.RESET_ALL} {Fore.MAGENTA}{Style.BRIGHT}{nuevo_dorsal}{Style.RESET_ALL}")
        
        input()
        os.system("cls")

        # Crear y agregar participante
        participante = Participante(dni, nombre, apellidos, federado_bool, nuevo_dorsal)
        self.participantes.append(participante)
        
        if federado_bool:
            precio = 10  # Precio más barato para federados
        else:
            precio = 20  # Precio más caro para no federados
        
        # Mostrar mensaje de precios
        print(f"\n{Fore.YELLOW}El precio de la inscripción es:{Style.RESET_ALL} {Fore.GREEN}{precio}€{Style.RESET_ALL}")
        print(f"{Fore.CYAN}Nota: Los federados tienen un descuento en la inscripción, por lo que su precio es más barato.{Style.RESET_ALL}")

        print(f"\n{Fore.GREEN}Participante registrado correctamente.{Style.RESET_ALL}\n")
        
        tabla = [
            [
                participante.dni,
                participante.nombre,
                participante.apellidos,
                "Sí" if participante.federado else "No",
                participante.dorsal,
                f"{precio}€"
            ]
        ]
        print(tabulate(tabla, headers=[f"{Fore.YELLOW}DNI{Style.RESET_ALL}", 
                                      f"{Fore.YELLOW}Nombre{Style.RESET_ALL}", 
                                      f"{Fore.YELLOW}Apellidos{Style.RESET_ALL}", 
                                      f"{Fore.YELLOW}Federado{Style.RESET_ALL}", 
                                      f"{Fore.YELLOW}Dorsal{Style.RESET_ALL}", 
                                      f"{Fore.YELLOW}Precio{Style.RESET_ALL}"], 
                       tablefmt="fancy_grid"))
        
        input("\nPulsa ENTER para continuar...")
        os.system("cls")

    def mostrar_todos(self):
        os.system("cls")
        print(f"{Back.BLUE}{Fore.WHITE}{Style.BRIGHT} LISTADO DE PARTICIPANTES {Style.RESET_ALL}\n")
        
        if not self.participantes:
            print(f"{Fore.RED}No hay participantes registrados.{Style.RESET_ALL}")
        else:
            # Preparamos los datos para mostrar
            tabla = [
                [
                    p.dni,
                    p.nombre,
                    p.apellidos,
                    "Sí" if p.federado else "No",
                    p.dorsal
                ] for p in self.participantes
            ]
            
            # Imprimir la tabla usando tabulate con el formato fancy_grid
            print(tabulate(tabla, headers=[f"{Fore.YELLOW}DNI{Style.RESET_ALL}", 
                                          f"{Fore.YELLOW}Nombre{Style.RESET_ALL}", 
                                          f"{Fore.YELLOW}Apellidos{Style.RESET_ALL}", 
                                          f"{Fore.YELLOW}Federado{Style.RESET_ALL}", 
                                          f"{Fore.YELLOW}Dorsal{Style.RESET_ALL}"], 
                           tablefmt="fancy_grid"))

    def eliminar_participantes(self, participante_buscar):
        os.system("cls")
        print(f"{Back.RED}{Fore.WHITE}{Style.BRIGHT} ELIMINAR PARTICIPANTE {Style.RESET_ALL}\n")
        
        if not self.participantes:
            print(f"{Fore.RED}Aún no hay participantes registrados{Style.RESET_ALL}")
            return
        else:
            for p in self.participantes:
                if p.dni == participante_buscar:
                    self.participantes.remove(p)
                    print(f"{Fore.GREEN}Participante eliminado correctamente{Style.RESET_ALL}")
                    return  
                else:
                    print(f"{Fore.RED}Ese DNI no está registrado{Style.RESET_ALL}")
                    return

    def modificar_participante(self):
        os.system("cls")
        print(f"{Back.BLUE}{Fore.WHITE}{Style.BRIGHT} MODIFICAR PARTICIPANTE {Style.RESET_ALL}\n")
        
        if not self.participantes:
            print(f"{Fore.RED}Aún no hay participantes registrados{Style.RESET_ALL}")
            return

        participante = None

        while not participante:
            dni = input(f"{Fore.CYAN}Introduce el DNI del participante que quieres modificar:{Style.RESET_ALL} ")
            for p in self.participantes:
                if p.dni == dni:
                    participante = p
                    break
            if not participante:
                print(f"{Fore.RED}DNI no registrado, inténtelo de nuevo{Style.RESET_ALL}")
                input()
                os.system("cls")

        campo = input(f"{Fore.CYAN}¿Qué dato del participante desea modificar (dni, nombre, apellidos, federado)?:{Style.RESET_ALL} ").strip().lower()
        nuevo_valor = input(f"{Fore.CYAN}¿Cuál es el nuevo dato?:{Style.RESET_ALL} ")

        match campo:
            case "dni":
                participante.dni = nuevo_valor
            case "nombre":
                participante.nombre = nuevo_valor
            case "apellidos":
                participante.apellidos = nuevo_valor
            case "federado":
                participante.federado = nuevo_valor
            case _:
                print(f"{Fore.RED}Campo no válido{Style.RESET_ALL}")
                return

        print(f"{Fore.GREEN}Participante modificado correctamente{Style.RESET_ALL}")

    def agregar_tiempo(self):
        os.system("cls")
        print(f"{Back.BLUE}{Fore.WHITE}{Style.BRIGHT} REGISTRO DE TIEMPOS {Style.RESET_ALL}\n")
        
        if not self.participantes:
            input(f"{Fore.RED}Aún no hay participantes registrados{Style.RESET_ALL}")
            os.system("cls")
            return

        participante = None

        while not participante:
            dni = input(f"{Fore.CYAN}DNI del participante al que quiere añadir el tiempo:{Style.RESET_ALL} ")
            for p in self.participantes:
                if p.dni == dni:
                    participante = p
                    break
            if not participante:
                print(f"{Fore.RED}DNI no registrado, inténtelo de nuevo.{Style.RESET_ALL}")
        
        for disciplina in ["natación", "ciclismo", "carrera"]:
            while True:
                tiempo = input(f"{Fore.CYAN}Tiempo de {disciplina} (FORMATO: 00:00:00):{Style.RESET_ALL} ")
                if len(tiempo) == 8 and tiempo[2] == ":" and tiempo[5] == ":":
                    h, m, s = tiempo.split(":")
                    if h.isdigit() and m.isdigit() and s.isdigit():
                        if 0 <= int(h) <= 99 and 0 <= int(m) <= 59 and 0 <= int(s) <= 59:
                            participante.tiempos[disciplina] = tiempo
                            break
                print(f"{Fore.RED}Formato inválido. Inténtelo de nuevo.{Style.RESET_ALL}")
        
        input(f"{Fore.GREEN}Tiempos registrados correctamente.{Style.RESET_ALL}")
        os.system("cls")
        
        tabla = [[
            participante.dorsal,
            participante.nombre + " " + participante.apellidos,
            participante.tiempos["natación"],
            participante.tiempos["ciclismo"],
            participante.tiempos["carrera"],
            self._sumar_tiempos(participante.tiempos.values())
        ]]
        print(tabulate(tabla, headers=[f"{Fore.YELLOW}Dorsal{Style.RESET_ALL}", 
                                      f"{Fore.YELLOW}Nombre{Style.RESET_ALL}", 
                                      f"{Fore.YELLOW}Natación{Style.RESET_ALL}", 
                                      f"{Fore.YELLOW}Ciclismo{Style.RESET_ALL}", 
                                      f"{Fore.YELLOW}Carrera{Style.RESET_ALL}", 
                                      f"{Fore.YELLOW}Total{Style.RESET_ALL}"], 
                       tablefmt="fancy_grid"))
        input("Pulsa ENTER para continuar...")
        os.system("cls")

    def ver_resultados(self):
        os.system("cls")
        print(f"{Back.BLUE}{Fore.WHITE}{Style.BRIGHT} RESULTADOS DE LA COMPETICIÓN {Style.RESET_ALL}\n")
        
        if not self.participantes:
            print(f"{Fore.RED}No hay resultados disponibles.{Style.RESET_ALL}")
            return

        tabla = []
        for p in self.participantes:
            tiempos = p.tiempos
            if all(tiempos.values()):  # Solo mostrar si tiene los 3 tiempos registrados
                total = self._sumar_tiempos(tiempos.values())
                tabla.append([
                    p.dorsal,
                    p.nombre + " " + p.apellidos,
                    tiempos['natación'],
                    tiempos['ciclismo'],
                    tiempos['carrera'],
                    total
                ])
        if tabla:
            print(tabulate(tabla, headers=[f"{Fore.YELLOW}Dorsal{Style.RESET_ALL}", 
                                          f"{Fore.YELLOW}Nombre{Style.RESET_ALL}", 
                                          f"{Fore.YELLOW}Natación{Style.RESET_ALL}", 
                                          f"{Fore.YELLOW}Ciclismo{Style.RESET_ALL}", 
                                          f"{Fore.YELLOW}Carrera{Style.RESET_ALL}", 
                                          f"{Fore.YELLOW}Total{Style.RESET_ALL}"], 
                           tablefmt="fancy_grid"))
        else:
            print(f"{Fore.RED}No hay participantes con los tiempos completos registrados.{Style.RESET_ALL}")       

    def _sumar_tiempos(self, lista_tiempos):
        os.system("cls")
        total_segundos = 0

        for tiempo in lista_tiempos:
            partes = tiempo.split(":")
            horas = int(partes[0])
            minutos = int(partes[1])
            segundos = int(partes[2])

            total_segundos += horas * 3600 + minutos * 60 + segundos

        horas_final = total_segundos // 3600
        minutos_final = (total_segundos % 3600) // 60
        segundos_final = total_segundos % 60

        return f"{horas_final:02}:{minutos_final:02}:{segundos_final:02}"
    
    def modificar_tiempo(self):
        os.system("cls")
        print(f"{Back.BLUE}{Fore.WHITE}{Style.BRIGHT} MODIFICAR TIEMPOS {Style.RESET_ALL}\n")
        
        if not self.participantes:
            print(f"{Fore.RED}Aún no hay participantes registrados.{Style.RESET_ALL}")
            return

        dni = input(f"{Fore.CYAN}Introduce el DNI del participante a modificar:{Style.RESET_ALL} ")
        participante = None

        for p in self.participantes:
            if p.dni == dni:
                participante = p
                break

        if not participante:
            print(f"{Fore.RED}DNI no registrado.{Style.RESET_ALL}")
            return

        print(f"{Fore.YELLOW}Disciplinas disponibles:{Style.RESET_ALL} natación, ciclismo, carrera")
        disciplina = input(f"{Fore.CYAN}¿Qué disciplina deseas modificar?:{Style.RESET_ALL} ").strip().lower()

        if disciplina not in participante.tiempos:
            print(f"{Fore.RED}Disciplina no válida.{Style.RESET_ALL}")
            return

        while True:
            nuevo_tiempo = input(f"{Fore.CYAN}Nuevo tiempo para {disciplina} (FORMATO 00:00:00):{Style.RESET_ALL} ")
            if len(nuevo_tiempo) == 8 and nuevo_tiempo[2] == ":" and nuevo_tiempo[5] == ":":
                h, m, s = nuevo_tiempo.split(":")
                if h.isdigit() and m.isdigit() and s.isdigit():
                    if 0 <= int(h) <= 99 and 0 <= int(m) <= 59 and 0 <= int(s) <= 59:
                        participante.tiempos[disciplina] = nuevo_tiempo
                        print(f"{Fore.GREEN}Tiempo modificado correctamente.{Style.RESET_ALL}")
                        return
            print(f"{Fore.RED}Formato inválido. Inténtalo nuevamente.{Style.RESET_ALL}")
            
    def mostrar_estadisticas(self):
        os.system("cls")
        print(f"{Back.BLUE}{Fore.WHITE}{Style.BRIGHT} ESTADÍSTICAS DE LA COMPETICIÓN {Style.RESET_ALL}\n")
        
        if not self.participantes:
            print(f"{Fore.RED}No hay participantes registrados.{Style.RESET_ALL}")
            return

        disciplinas = ["natación", "ciclismo", "carrera"]
        tabla = []

        for disciplina in disciplinas:
            tiempos_disciplina = []

            for p in self.participantes:
                tiempo = p.tiempos.get(disciplina)
                if tiempo:
                    h, m, s = tiempo.split(":")
                    total_segundos = int(h) * 3600 + int(m) * 60 + int(s)
                    tiempos_disciplina.append((total_segundos, p))

            if tiempos_disciplina:
                tiempos_disciplina.sort()
                mejor = tiempos_disciplina[0]
                peor = tiempos_disciplina[-1]

                suma = sum([t[0] for t in tiempos_disciplina])
                media = suma // len(tiempos_disciplina)
                h, m, s = media // 3600, (media % 3600) // 60, media % 60
                media_str = f"{h:02}:{m:02}:{s:02}"

                tabla.append([
                    disciplina.capitalize(),
                    f"{mejor[1].nombre} {mejor[1].apellidos} ({mejor[1].dorsal})",
                    f"{peor[1].nombre} {peor[1].apellidos} ({peor[1].dorsal})",
                    media_str
                ])
            else:
                tabla.append([disciplina.capitalize(), "—", "—", "—"])

        print(tabulate(tabla, headers=[f"{Fore.YELLOW}Disciplina{Style.RESET_ALL}", 
                                      f"{Fore.YELLOW}Mejor Tiempo{Style.RESET_ALL}", 
                                      f"{Fore.YELLOW}Peor Tiempo{Style.RESET_ALL}", 
                                      f"{Fore.YELLOW}Promedio{Style.RESET_ALL}"],
                       tablefmt="fancy_grid"))

input()