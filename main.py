from catapulta.game import Game


def print_enemies(enemies):
    print("Enemigos disponibles:")
    for i, e in enumerate(enemies):
        status = "VIVO" if e.is_alive() else "MUERTO"
        print(f"[{i}] {e.name} - HP: {e.health} - Dist: {e.distance} - Tama\u00f1o: {e.size} - {status}")


def print_inventory(inv):
    print("\nInventario:")
    for k, v in inv.items():
        print(f"- {k}:")
        for i, item in enumerate(v):
            print(f"   [{i}] {item}")


def get_multiple_indices(prompt):
    while True:
        try:
            indices = input(prompt).strip()
            if not indices:  # si está vacío, devolver lista vacía
                return []
            # convertir string "0,1,2" a lista [0,1,2]
            return [int(i.strip()) for i in indices.split(',')]
        except ValueError:
            print("Por favor, introduce números separados por comas (ej: 0,1) o deja vacío")
            continue

def get_single_index(prompt, max_idx):
    while True:
        try:
            idx = input(prompt).strip()
            if not idx:  # si está vacío, usar 0
                return 0
            num = int(idx)
            if 0 <= num <= max_idx:
                return num
            print(f"Por favor, introduce un número entre 0 y {max_idx}")
        except ValueError:
            print("Por favor, introduce un número válido o deja vacío para usar 0")
            continue

def build_interactive_catapult(game):
    inv = game.list_inventory()
    print("\nElige las piezas para tu catapulta (Enter para omitir/usar primera opción):")
    
    print("\nPALOS disponibles (puedes elegir varios, separa con comas):")
    for i, stick in enumerate(inv["sticks"]):
        print(f"   [{i}] Longitud: {stick.length}cm, Calidad: {stick.quality}")
    sticks = get_multiple_indices("Índices de palos (ej: 0,1): ")
    
    print("\nGOMAS disponibles (puedes elegir varias, separa con comas):")
    for i, rubber in enumerate(inv["rubberbands"]):
        print(f"   [{i}] Cantidad: {rubber.count}, Elasticidad: {rubber.elasticity}")
    rubbers = get_multiple_indices("Índices de gomas (ej: 0): ")
    
    print("\nTAPÓN disponible:")
    for i, stopper in enumerate(inv["stoppers"]):
        print(f"   [{i}] Tamaño: {stopper.size}, Bonus material: {stopper.material_bonus}")
    stopper_idx = get_single_index("Índice del tapón: ", len(inv["stoppers"])-1)
    
    print("\nCORCHO disponible:")
    for i, cork in enumerate(inv["corks"]):
        print(f"   [{i}] Masa: {cork.mass}g, Factor forma: {cork.shape_factor}")
    cork_idx = get_single_index("Índice del corcho: ", len(inv["corks"])-1)
    
    print("\nPEGAMENTO disponible:")
    for i, glue in enumerate(inv["glues"]):
        print(f"   [{i}] Cantidad: {glue.amount}ml, Fuerza: {glue.strength}")
    glue_idx = get_single_index("Índice del pegamento: ", len(inv["glues"])-1)
    
    game.build_catapult(sticks_idx=sticks, rubbers_idx=rubbers,
                       stopper_idx=stopper_idx, cork_idx=cork_idx, glue_idx=glue_idx)
    stats = game.catapult.compute_stats()
    print("\nCatapulta construida! Estadísticas:")
    print(f"- Fuerza: {stats['force']}")
    print(f"- Precisión: {stats['accuracy']}")
    print(f"- Masa proyectil: {stats['mass']}g")
    print(f"- Aerodinámica: {stats['aerodynamics']}")

def main():
    game = Game()
    print("Bienvenido a la simulación de Catapulta. Construye y dispara para eliminar enemigos!\n")

    while True:
        print('\n--- MENU ---')
        print('1) Mostrar inventario')
        print('2) Construir catapulta (personalizada)')
        print('3) Ver enemigos')
        print('4) Atacar enemigo')
        print('5) Salir')
        choice = input('Elige una opción: ').strip()

        if choice == '1':
            inv = game.list_inventory()
            print_inventory(inv)
        elif choice == '2':
            build_interactive_catapult(game)
        elif choice == '3':
            print_enemies(game.get_enemies())
        elif choice == '4':
            print_enemies(game.get_enemies())
            idx = input('Selecciona el indice del enemigo a atacar: ').strip()
            try:
                i = int(idx)
                res = game.attack_enemy(i)
                print('Resultado del disparo:')
                print('Impacto:', res['result']['hit'], 'Prob:', res['result']['impact_prob'], 'Daño:', res['result']['damage'])
                if not res['result']['hit']:
                    print('Fallaste el disparo.')
                else:
                    print(f"{res['enemy'].name} ahora tiene {res['enemy'].health} HP")
            except Exception as e:
                print('Entrada invalida o error:', e)
        elif choice == '5':
            print('Saliendo. Gracias por jugar!')
            break
        else:
            print('Opcion no valida.')


if __name__ == '__main__':
    main()


