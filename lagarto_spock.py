from experta import *

class Jugador(Fact): pass
class Computadora(Fact): pass

class Juego(KnowledgeEngine):

    # --- Empates ---
    @Rule(AND(Jugador(tirada='piedra'), Computadora(tirada='piedra')))
    def empate_piedra(self):
        print("Empate")

    @Rule(AND(Jugador(tirada='papel'), Computadora(tirada='papel')))
    def empate_papel(self):
        print("Empate")

    @Rule(AND(Jugador(tirada='tijera'), Computadora(tirada='tijera')))
    def empate_tijera(self):
        print("Empate")

    @Rule(AND(Jugador(tirada='lagarto'), Computadora(tirada='lagarto')))
    def empate_lagarto(self):
        print("Empate")

    @Rule(AND(Jugador(tirada='spock'), Computadora(tirada='spock')))
    def empate_spock(self):
        print("Empate")


    # --- Jugador gana ---
    @Rule(AND(Jugador(tirada='tijera'), Computadora(tirada='papel')))
    def jugador_tijera_papel(self):
        print("¡Ganó el jugador!")

    @Rule(AND(Jugador(tirada='tijera'), Computadora(tirada='lagarto')))
    def jugador_tijera_lagarto(self):
        print("¡Ganó el jugador!")

    @Rule(AND(Jugador(tirada='papel'), Computadora(tirada='piedra')))
    def jugador_papel_piedra(self):
        print("¡Ganó el jugador!")

    @Rule(AND(Jugador(tirada='papel'), Computadora(tirada='spock')))
    def jugador_papel_spock(self):
        print("¡Ganó el jugador!")

    @Rule(AND(Jugador(tirada='piedra'), Computadora(tirada='tijera')))
    def jugador_piedra_tijera(self):
        print("¡Ganó el jugador!")

    @Rule(AND(Jugador(tirada='piedra'), Computadora(tirada='lagarto')))
    def jugador_piedra_lagarto(self):
        print("¡Ganó el jugador!")

    @Rule(AND(Jugador(tirada='lagarto'), Computadora(tirada='papel')))
    def jugador_lagarto_papel(self):
        print("¡Ganó el jugador!")

    @Rule(AND(Jugador(tirada='lagarto'), Computadora(tirada='spock')))
    def jugador_lagarto_spock(self):
        print("¡Ganó el jugador!")

    @Rule(AND(Jugador(tirada='spock'), Computadora(tirada='tijera')))
    def jugador_spock_tijera(self):
        print("¡Ganó el jugador!")

    @Rule(AND(Jugador(tirada='spock'), Computadora(tirada='piedra')))
    def jugador_spock_piedra(self):
        print("¡Ganó el jugador!")


    # --- Computadora gana ---
    @Rule(AND(Computadora(tirada='tijera'), Jugador(tirada='papel')))
    def comp_tijera_papel(self):
        print("¡Ganó la computadora!")

    @Rule(AND(Computadora(tirada='tijera'), Jugador(tirada='lagarto')))
    def comp_tijera_lagarto(self):
        print("¡Ganó la computadora!")

    @Rule(AND(Computadora(tirada='papel'), Jugador(tirada='piedra')))
    def comp_papel_piedra(self):
        print("¡Ganó la computadora!")

    @Rule(AND(Computadora(tirada='papel'), Jugador(tirada='spock')))
    def comp_papel_spock(self):
        print("¡Ganó la computadora!")

    @Rule(AND(Computadora(tirada='piedra'), Jugador(tirada='tijera')))
    def comp_piedra_tijera(self):
        print("¡Ganó la computadora!")

    @Rule(AND(Computadora(tirada='piedra'), Jugador(tirada='lagarto')))
    def comp_piedra_lagarto(self):
        print("¡Ganó la computadora!")

    @Rule(AND(Computadora(tirada='lagarto'), Jugador(tirada='papel')))
    def comp_lagarto_papel(self):
        print("¡Ganó la computadora!")

    @Rule(AND(Computadora(tirada='lagarto'), Jugador(tirada='spock')))
    def comp_lagarto_spock(self):
        print("¡Ganó la computadora!")

    @Rule(AND(Computadora(tirada='spock'), Jugador(tirada='tijera')))
    def comp_spock_tijera(self):
        print("¡Ganó la computadora!")

    @Rule(AND(Computadora(tirada='spock'), Jugador(tirada='piedra')))
    def comp_spock_piedra(self):
        print("¡Ganó la computadora!")


# --- Ejemplo de uso ---
motor = Juego()
motor.reset()
motor.declare(Jugador(tirada='tijera'))
motor.declare(Computadora(tirada='lagarto'))
motor.run()
