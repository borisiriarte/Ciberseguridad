#1.- Create, read and update a dictionary
#Dictionaries and Structuring
active = {
    "hostname": "srv_web_01",
    "ip": "192.168.1.10",
    "port": 443,
    "active": True,
    "hello": [1,2,3,4,5]
}

print(active)
print(active["hostname"])
# print(active["s"])
print(active["hello"])
print(active.get("hostnam", "not what you looking for"))
#Update an existing value and add a new one
active["port"] = 8443
active["system_os"] = "Linux"

print(active)

#Safe use of get to avoid KeyError

owner = active.get("owner")
print(owner, "")

#2.-Read with Keys() , values() and items() and use in
failed_attempts = {
    "ana": 2,
    "carlos": 5,
    "elena": 1,
}

#Verifyt if there is a key(by default "in" searches in keys)
if "carlos" in failed_attempts:
    print("Carlos has records of failed attemps")
#Verify if there is an specific value
print(5 in failed_attempts.values(), "------------------")
#Iterate over key and value simultaneously
for user, counter in failed_attempts.items():
    print(f"User: {user} -> {counter} attemps")

#3.- Counting occurrences with setdefault()
events = ["login_ok", "login_fail", "login_fail", "logout", "login_fail"]
summarizing_events = {}

for event in events:
    summarizing_events.setdefault(event, 0)
    summarizing_events[event] +=1

print(summarizing_events, "this one------")

#Structure data: Tic-Tac-Toe and nested dictionaries
table = {
    "arriba-izq": "X", "arriba-med": "O", "arriba-der": " ",
    "medio-izq": " ", "medio-med": "X", "medio-der": " ",
    "abajo-izq": " ", "abajo-med": " ", "abajo-der": "O",
}
print(table.values())
print("---------")

def mostrar_tablero(b):
    print(f"{b['arriba-izq']} | {b['arriba-med']} | {b['arriba-der']}")
    print("--+---+--")
    print(f"{b['medio-izq']} | {b['medio-med']} | {b['medio-der']}")
    print("--+---+--")
    print(f"{b['abajo-izq']} | {b['abajo-med']} | {b['abajo-der']}")

mostrar_tablero(table)

#bested structuring: dictiornay of dictionaries
import pprint
equipment_inventory = {
    "laptop-01": {"user": "Sofia", "encrypted": True},
    "laptop-02": {"user": "Mateo", "encrypted": False},
}

pprint.pprint(equipment_inventory)

#Excercises
print("\n---------------------------Exercises---------------------------\n")
print("\n---------------------------Exercise number 1---------------------------\n")

connections = [("FW-1", "SW-A"),("SW-A","SRV-1"),("FW-1","DMZ-1")]

def build_connections_map(connections):
    conn_map = {}
    for connection in connections:
        node_a = connection[0]
        node_b = connection[1]
        #This creates the key and value if it doesn't exist inside the dictionary
        conn_map.setdefault(node_a, [])
        conn_map.setdefault(node_b, [])

        if node_b not in conn_map[node_a]:
            conn_map[node_a].append(node_b)

        if node_a not in conn_map[node_b]:
            conn_map[node_b].append(node_a)

    return conn_map
print(build_connections_map(connections))

print("\n---------------------------Exercise number 2---------------------------\n")

print(build_connections_map(connections))
a = {"rope": 2, "torch": 3, "arrow": 10}
b = {"rope": 1, "torch": -3, "arrow": -4, "ruby": 2}

def strict_inventory_update(formatted_inventory, changes):
    strict_inventory = {}

    for key, value in changes.items():
        if key in formatted_inventory:
            new_value = formatted_inventory[key] + value
            if new_value > 0:
                strict_inventory.setdefault(key, new_value)
        else:
            if value > 0:
                strict_inventory.setdefault(key, value)

    return strict_inventory
print(strict_inventory_update(a, b))

print("\n---------------------------Exercise number 3---------------------------\n")

incidents = [
    {"severity": "alta", "estado": "abierto"},
    {"severity": "alta", "estado": "cerrado"},
    {"severity": "alta", "estado": "abierto"},
    {"severity": "media", "estado": "cerrado"},
    {"severity": "baja", "estado": "abierto"},
]

def group_incidents(incidents):

    grouped_incidents = {}

    for incident in incidents:
        severity = incident["severity"]
        estado = incident["estado"]

        grouped_incidents.setdefault(severity, {"abierto": 0, "cerrado": 0})
        grouped_incidents[severity].setdefault(estado, 0)
        grouped_incidents[severity][estado] += 1

    return grouped_incidents

print(group_incidents(incidents))

print("\n---------------------------Exercise number 4---------------------------\n")

board = {
    'top-L': 'X', 'top-M': ' ', 'top-R': ' ',
    'mid-L': ' ', 'mid-M': 'O', 'mid-R': ' ',
    'low-L': ' ', 'low-M': ' ', 'low-R': 'X',
}

def is_valid_board(table):
    expected_keys = [
    'top-L', 'top-M', 'top-R',
    'mid-L', 'mid-M', 'mid-R',
    'low-L', 'low-M', 'low-R',
    ]

    expected_values = ["X", "O", " "]

    if len(table) != 9:
        return False
    values_counter = {}

    for key, value in table.items():
        if key not in expected_keys:
            return False

        if value not in expected_values:
            return False

        values_counter.setdefault(value, 0)
        values_counter[value] += 1

    xs = values_counter.get("X", 0)
    os = values_counter.get("O", 0)
    if os > xs or (xs -os) > 1:
        return False

    return True

print(is_valid_board(board))

print("\n---------------------------Exercise number 5---------------------------\n")

b = {
    "red": {"puerto": 8080, "timeout": 30},
    "logs": {"nivel": "INFO"},
}

o = {
    "red": {"puerto": 9090, "ssl": True},
    "auth": {"reintentos": 3},
    "hello": {"many": 9}
}

def merge_configuration(base, override):
    overrode = {}
    for key, value in (base| override).items():
        val_base = base.get(key)
        val_over = override.get(key)
        if key in base and key in override:
            if isinstance(val_base, dict) and isinstance(val_over, dict):
                merged = val_base|val_over
                overrode[key] = merged
            else:
                overrode[key] = val_over
        else:
            overrode[key] = value

    return overrode

print(merge_configuration(b, o))


def better_merge_configuration(base, override):
    merged = {}

    #1. Copy every section and its parameters from base
    for section, params, in base.items():
        merged[section]= {}
        for param, value in params.items():
            merged[section][param] = value

    #2. Apply or add override parameters (these take precedence in the event of a conflict)
    for section, params in override.items():
        section_dict = merged.setdefault(section, {})
        for param, value in params.items():
            section_dict[param] = value

    return merged

print(better_merge_configuration(b, o))

print("\n---------------------------Exercise number 6---------------------------\n")

import pprint

scores = {'Ana': 120, 'Luis': 150, 'Sofía': 120, 'Leo': 90}

def group_by_score(players_scores):
    players_by_score = {}
    for player, score in players_scores.items():
        players_by_score.setdefault(score, []).append(player)

    return players_by_score

pprint.pprint(group_by_score(scores))

print("\n---------------------------Exercise number 7---------------------------\n")
import copy
permissions_per_rol = {
    'admin': ['leer', 'escribir', 'borrar'],
    'lector': ['leer'],
    'auditor': ['leer', 'exportar']}

def audit_permissions(permissions):
    shared_permits = {}
    exclusive_permits = {}
    for rol, permission in permissions.items():
        for permit in permission:
            shared_permits.setdefault(permit, [])
            shared_permits[permit].append(rol)

    for permit, rol in copy.deepcopy(shared_permits).items():
        if len(rol) == 1:
            exclusive_permits[permit] = rol[0]
            shared_permits.pop(permit)

    rol_per_permissions = {
        "shared_permits" : shared_permits,
        "exclusive_permits": exclusive_permits
    }
    return rol_per_permissions

def better_autdit_permissions(permissions):
    roles_by_permit = {}

    for rol, permits in permissions.items():
        for permit in permits:
            permit_roles= roles_by_permit.setdefault(permit, [])
            if rol not in permit_roles:
                permit_roles.append(rol)

    shared_permits = {}
    exclusive_permits = {}

    for permit, roles in roles_by_permit.items():
        if len(roles) >= 2:
            shared_permits[permit] = roles
        elif len(roles) == 1:
            exclusive_permits[permit] = roles[0]

    return {
        "shared_permits": shared_permits,
        "exclusive_permits": exclusive_permits
    }


print(audit_permissions(permissions_per_rol))
print(better_autdit_permissions(permissions_per_rol))

print("\n---------------------------Exercise number 9---------------------------\n")
import copy
usuario = {"nombre": "Ana", "edad": 25, "ciudad": "Cochabamba"}

def create(current_state,key , value):
    current_state[key] = value
    return current_state

def delete(current_state, key):
    current_state.pop(key, None)
    return current_state

def undo(archives):
    if archives:
        return archives.pop()
    return None

def archive(archives, previous_state):
    state = copy.deepcopy(previous_state)
    if not archives or state != archives[-1]:
        archives.append(state)
    print("previous state: " ,archives)


def apply_commands(initial_state, commands):

    current_state = copy.deepcopy(initial_state)
    archives = []

    for command in commands:
        action = command[0]

        if action == "set":
            _, key, value = command
            if key not in current_state or current_state[key] != value:
                archive(archives, current_state)
                current_state =  create(current_state, key, value)

        elif action == "del":
            _, key = command
            if key in current_state:
                archive(archives, current_state)
                current_state =  delete(current_state, key)

        elif action == "undo":
            previous = undo(archives)
            if previous is not None:
                current_state = previous

    return ("current state: ", current_state, "--------------------------")

comandos = [
    ("set", "edad", 26),
    ("set", "edad", 26),      # No cambia nada
    ("del", "ciudad"),
    ("del", "inexistente"),   # No existe
    ("undo",),                # Recupera 'ciudad'
    ("undo",),                # Recupera 'edad': 25
]

print(apply_commands(usuario, comandos))
print("Original intacto:", usuario)


print("\n---------------------------Exercise number 10---------------------------\n")

catalogo = {
    "electronica": {
        "ELEC-001": {"nombre": "Auriculares inalámbricos", "stock": 15, "activo": True},
        "ELEC-002": {"nombre": "Teclado mecánico", "stock": 4, "activo": True},
        "ELEC-003": {"nombre": "Monitor 27 pulgadas", "stock": 0, "activo": True},
        "ELEC-004": {"nombre": "Cámara web HD", "stock": 20, "activo": False},
    },
    "hogar": {
        "HOG-101": {"nombre": "Lámpara de escritorio", "stock": 12, "activo": True},
        "HOG-102": {"nombre": "Cafetera eléctrica", "stock": 8, "activo": True},
        "HOG-103": {"nombre": "Aspiradora portátil", "stock": 5, "activo": False},
    },
    "oficina": {
        "OFI-201": {"nombre": "Silla ergonómica", "stock": 7, "activo": True},
        "OFI-202": {"nombre": "Organizador de cables", "stock": 25, "activo": True},
    },
}

def search_avaliable_products(catalog, min_stock):
    avalibility_catalog = {}
    for category, codes in catalog.items():
        for code, prod in codes.items():
            if prod["activo"] and prod["stock"] >= min_stock:
                avalibility_catalog.setdefault(code, {})
                avalibility_catalog[code]["category"] = category
                avalibility_catalog[code]["name"] = prod["nombre"]
                avalibility_catalog[code]["stock"] = prod["stock"]
    return avalibility_catalog

print(search_avaliable_products(catalogo, 9))