"""Contenido de la guía. Edita este archivo para cambiar textos y videos."""


def yt(codigo):
    return f"https://www.youtube.com/watch?v={codigo}"


# Parte 1: componentes de la computadora
COMPONENTES = [
    {
        "id": "cpu",
        "nombre": "Procesador (CPU)",
        "resumen": "Ejecuta las instrucciones de los programas.",
        "funciones": [
            "Realiza cálculos aritméticos y operaciones lógicas.",
            "Coordina el trabajo de los demás componentes mediante la unidad de control.",
            "Sus núcleos e hilos permiten atender varias tareas a la vez.",
        ],
        "relacion": "El sistema operativo decide qué proceso usa la CPU y por cuánto tiempo (planificación).",
        "videos": [("Cada parte de una computadora explicada", yt("IbishIEmMWc")),
                   ("Cómo funciona realmente una computadora", yt("LKH37OnlwMk"))],
    },
    {
        "id": "ram",
        "nombre": "Memoria RAM",
        "resumen": "Guarda temporalmente lo que se está usando.",
        "funciones": [
            "Mantiene los programas abiertos y sus datos al alcance de la CPU.",
            "Es volátil: su contenido se pierde al apagar el equipo.",
            "A mayor capacidad, más programas pueden trabajar sin recurrir al disco.",
        ],
        "relacion": "El sistema operativo reparte la memoria entre procesos y evita que se interfieran.",
        "videos": [("Fundamentos de hardware desde cero", yt("aK0IuLv437Q")),
                   ("Qué hace cada componente de una PC", yt("A08VOjSa-5w"))],
    },
    {
        "id": "almacenamiento",
        "nombre": "Almacenamiento (SSD y HDD)",
        "resumen": "Conserva la información de forma permanente.",
        "funciones": [
            "Guarda el sistema operativo, los programas y los archivos.",
            "El SSD no tiene partes móviles y es mucho más rápido que el HDD.",
            "El HDD usa discos giratorios y suele ofrecer más capacidad por el mismo precio.",
        ],
        "relacion": "El sistema de archivos (NTFS, ext4, etc.) organiza cómo se guarda y se encuentra cada dato.",
        "videos": [("Cada componente de tu PC en 8 minutos", yt("FQH4oTgmudw"))],
    },
    {
        "id": "placa",
        "nombre": "Placa madre",
        "resumen": "Conecta y comunica todos los componentes.",
        "funciones": [
            "Aloja el procesador (socket), la memoria y las tarjetas de expansión.",
            "El chipset administra la comunicación entre las partes.",
            "Contiene el firmware (BIOS o UEFI) que inicia el equipo.",
        ],
        "relacion": "El firmware revisa el hardware y entrega el control al cargador del sistema operativo.",
        "videos": [("Placa base: cuál es su función", yt("6McEzZXPxG8")),
                   ("Socket, chipset y función de la placa madre", yt("y-mesuY0sto"))],
    },
    {
        "id": "fuente",
        "nombre": "Fuente de poder y refrigeración",
        "resumen": "Entregan energía estable y controlan la temperatura.",
        "funciones": [
            "La fuente convierte la corriente alterna en corriente continua.",
            "Los disipadores y ventiladores retiran el calor.",
            "Un exceso de temperatura reduce el rendimiento o apaga el equipo.",
        ],
        "relacion": "El sistema operativo participa en la gestión de energía y puede mostrar temperaturas.",
        "videos": [("Todos los componentes del PC en 13 minutos", yt("2vD1mlHifZU"))],
    },
    {
        "id": "perifericos",
        "nombre": "Periféricos de entrada y salida",
        "resumen": "Permiten que la persona y la máquina se comuniquen.",
        "funciones": [
            "Entrada: teclado, ratón, micrófono, escáner.",
            "Salida: monitor, impresora, parlantes.",
            "Mixtos: pantalla táctil, memoria USB, tarjeta de red.",
        ],
        "relacion": "Los controladores (drivers) permiten que el sistema operativo use cada dispositivo.",
        "videos": [("Periféricos de entrada y salida, explicación sencilla", yt("PUV_ovSbLmc")),
                   ("Dispositivos de entrada, salida, mixtos y de almacenamiento", yt("HBmXlPcH8-c"))],
    },
]

# Puente entre la parte 1 y la parte 2
SISTEMA_OPERATIVO = {
    "funciones": [
        ("Procesos", "Crea, pausa y termina programas en ejecución."),
        ("Memoria", "Asigna y libera RAM según cada proceso."),
        ("Archivos", "Organiza carpetas, permisos y almacenamiento."),
        ("Dispositivos", "Controla el hardware mediante controladores."),
        ("Seguridad", "Gestiona usuarios, contraseñas y permisos."),
        ("Red", "Permite compartir recursos y ofrecer servicios."),
    ],
    "videos": [("¿Qué es un sistema operativo?", yt("vpjOlz_fy7M")),
               ("Todos los sistemas operativos en 7 minutos", yt("gzZxaFBrBr4")),
               ("Gestión de procesos, memoria y almacenamiento en Windows y Linux", yt("64OZMRqC_1s"))],
}

# Parte 2: servidor
COMPARACION = [
    ("Procesador", "De consumo, pocos núcleos", "De servidor, muchos núcleos; a veces dos o más procesadores"),
    ("Memoria", "RAM común", "RAM ECC, que detecta y corrige errores"),
    ("Almacenamiento", "Uno o dos discos", "Varios discos, normalmente en RAID"),
    ("Energía", "Una fuente", "Fuentes redundantes"),
    ("Funcionamiento", "Por horas", "Continuo, las 24 horas"),
    ("Administración", "Frente al equipo", "Remota, por red"),
]

VIDEOS_SERVIDOR = [
    ("¿Qué es un servidor, en realidad?", yt("tK3fWxEiCsE")),
    ("Principales características de un servidor físico", yt("rxGJefJZ5s0")),
    ("Servidor físico vs. servidor virtual", yt("LD8lL-C4H9c")),
    ("Introducción a la virtualización con Proxmox", yt("mJggAddZ1XA")),
]

# Datos del servidor que se llenan desde la página: (clave, etiqueta, ejemplo)
CAMPOS_SERVIDOR = [
    ("nombre", "Nombre del servidor", "Ej.: SRV-LAB-01"),
    ("ubicacion", "Ubicación", "Ej.: sede, bloque y sala"),
    ("responsable", "Área o persona responsable", "Ej.: área de Sistemas"),
    ("marca_modelo", "Marca y modelo", "Según la etiqueta del equipo"),
    ("procesador", "Procesador", "Modelo, cantidad y núcleos"),
    ("memoria", "Memoria RAM", "Capacidad y tipo"),
    ("almacenamiento", "Almacenamiento", "Discos, capacidad y RAID"),
    ("red", "Red", "Velocidad y cantidad de puertos"),
    ("energia", "Fuente y respaldo eléctrico", "Fuentes y UPS"),
    ("sistema", "Sistema operativo", "Nombre y versión"),
    ("servicios", "Servicios que ofrece", "Ej.: web, archivos, base de datos"),
    ("observaciones", "Observaciones", "Mantenimiento, notas, etc."),
]
