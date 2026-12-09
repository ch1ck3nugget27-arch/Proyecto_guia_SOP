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


# Parte 3: instalar sistemas operativos y cuidar los datos
TECLAS_ARRANQUE = [
    ("Dell, Acer, Lenovo, Gigabyte", "F12"),
    ("HP", "Esc o F9"),
    ("ASUS", "Esc o F8"),
    ("MSI", "F11"),
]

INSTALACION = [
    {
        "id": "windows",
        "nombre": "Instalar Windows",
        "resumen": "Instalación limpia de Windows 11 desde un USB de arranque.",
        "antes": [
            "Un USB de 8 GB o más y otra computadora con internet para crearlo.",
            "Copia de seguridad de tus archivos: la instalación limpia borra el disco.",
            "Si es laptop, conectada al cargador.",
            "La clave de producto es opcional: si no la tienes, Windows se activa después.",
        ],
        "pasos": [
            ("Revisa los requisitos", "Windows 11 pide procesador de 64 bits, 4 GB de RAM, 64 GB de almacenamiento, UEFI con arranque seguro y TPM 2.0. Si tu PC no los cumple, Linux es una buena alternativa."),
            ("Crea el USB de instalación", "En otra PC descarga la herramienta de creación de medios desde microsoft.com/software-download (o la ISO y el programa Rufus). El USB se borra por completo."),
            ("Arranca desde el USB", "Reinicia y abre el menú de arranque con la tecla de tu marca (mira el recuadro de arriba). Elige el USB, de preferencia la entrada que diga UEFI."),
            ("Inicia el instalador", "Elige idioma y teclado y pulsa Instalar ahora. Si no tienes clave, elige “No tengo clave de producto”. Selecciona la edición y acepta los términos."),
            ("Elige la instalación personalizada", "Selecciona “Personalizada: instalar solo Windows”. Es la opción que te deja escoger dónde instalar."),
            ("Elige el disco de destino", "Selecciona el espacio sin asignar o la partición donde irá Windows y pulsa Siguiente. Windows crea solo las particiones que necesita."),
            ("Espera y configura", "El equipo se reinicia varias veces. Al final configura región, red y cuenta de usuario."),
            ("Deja el sistema listo", "Ejecuta Windows Update, instala los controladores (drivers) de tu marca y activa Windows."),
        ],
        "cuidado": "Borrar o formatear una partición elimina sus datos para siempre. Si el disco tiene información o ya tiene otro sistema, revisa antes las secciones de respaldo y de dual boot.",
        "videos": [("Instalar Windows 11 desde USB, paso a paso y sin clave", yt("nxbZ0HDYWiE")),
                   ("Instalar Windows 11 desde cero: guía completa", yt("QpXpuEFLo8E")),
                   ("Formatear e instalar Windows 11 (instalación limpia)", yt("UVu3DV8oOdc"))],
    },
    {
        "id": "linux",
        "nombre": "Instalar Linux (Ubuntu)",
        "resumen": "Instalación de Ubuntu Desktop desde un USB, probándolo antes sin tocar el disco.",
        "antes": [
            "Un USB de 8 GB o más y otra computadora con internet para crearlo.",
            "Copia de seguridad de tus archivos si el disco ya tiene información.",
            "Al menos 25 GB libres de disco; con 50 GB o más trabajas con comodidad.",
        ],
        "pasos": [
            ("Descarga la ISO", "Baja Ubuntu Desktop (versión LTS) desde ubuntu.com. Linux Mint es otra opción amigable para empezar."),
            ("Crea el USB", "Con Rufus (en Windows) o balenaEtcher, graba la ISO en el USB. Su contenido se borra."),
            ("Arranca desde el USB", "Reinicia y abre el menú de arranque con la tecla de tu marca. Elige el USB."),
            ("Prueba antes de instalar", "Elige “Try Ubuntu” para comprobar que pantalla, teclado y Wi-Fi funcionan. Es seguro: no cambia el disco."),
            ("Inicia el instalador", "Desde el escritorio de prueba abre “Install Ubuntu”. Elige idioma, teclado y red, y la instalación interactiva."),
            ("Elige dónde instalar", "“Borrar disco e instalar Ubuntu” usa todo el disco y elimina lo que haya. Para conservar Windows, sigue la sección de dual boot."),
            ("Zona horaria y usuario", "Define tu zona horaria, tu nombre de usuario y una contraseña que recuerdes. Espera a que termine la copia de archivos."),
            ("Reinicia y actualiza", "Retira el USB cuando lo pida. Ya en Ubuntu, abre una terminal y ejecuta <code>sudo apt update &amp;&amp; sudo apt upgrade</code>."),
        ],
        "cuidado": "“Borrar disco” elimina todo lo que haya en él, incluido Windows. Verifica que el disco elegido sea el correcto antes de continuar.",
        "videos": [("Cómo instalar Ubuntu 24.04 en tu PC (explicado fácil)", yt("Ss7yQxGrYAM")),
                   ("Instalar Ubuntu paso a paso desde USB para principiantes", yt("KMrrPShWcx4")),
                   ("3 formas de instalar Ubuntu 24.04: solo o junto a Windows", yt("kKLuQBXLsyg"))],
    },
    {
        "id": "dualboot",
        "nombre": "Dos sistemas en una PC (dual boot)",
        "resumen": "Windows y Linux en el mismo equipo: al encender, un menú te deja elegir cuál iniciar.",
        "antes": [
            "Windows ya instalado y funcionando. Instala siempre Windows primero y Linux después.",
            "Al menos 50 GB libres para Linux; entre 80 y 100 GB es más cómodo.",
            "El USB de Ubuntu listo (mira la sección “Instalar Linux”).",
            "Copia de seguridad de tus datos importantes.",
        ],
        "pasos": [
            ("Respalda tus datos", "Aunque el proceso es seguro, tocar particiones siempre tiene riesgo. Copia lo importante antes de empezar."),
            ("Libera espacio en Windows", "Abre Administración de discos, clic derecho en la unidad C: y elige Reducir volumen. Escribe cuánto liberar en MB (80000 son unos 80 GB). Deja ese espacio “sin asignar”: no lo formatees."),
            ("Desactiva el inicio rápido", "En Panel de control, Opciones de energía, “Elegir el comportamiento de los botones de inicio/apagado”, desactiva “Activar inicio rápido”. Así Windows no deja el disco bloqueado."),
            ("Guarda la clave de BitLocker", "Si tu Windows usa BitLocker o cifrado de dispositivo, guarda la clave de recuperación de 48 dígitos (en account.microsoft.com/devices/recoverykey) antes de cambiar el arranque."),
            ("Arranca el USB de Ubuntu", "Abre el menú de arranque, elige el USB e inicia el instalador."),
            ("Instala junto a Windows", "Elige “Instalar Ubuntu junto a Windows Boot Manager”. Si prefieres hacerlo a mano, usa solo el espacio sin asignar que liberaste."),
            ("Reinicia y elige sistema", "Al encender aparece el menú GRUB con Ubuntu y Windows Boot Manager. Elige con las flechas y Enter."),
            ("Si Windows no aparece", "Inicia Ubuntu, abre una terminal y ejecuta <code>sudo update-grub</code>. Detecta Windows y lo añade al menú."),
            ("Arregla la hora", "Es común que Windows y Linux muestren horas distintas. En Ubuntu ejecuta <code>sudo timedatectl set-local-rtc 1 --adjust-system-clock</code>."),
        ],
        "cuidado": "No borres la partición EFI (pequeña, de unos 100 a 500 MB) ni la de Windows. Si el instalador no ve el disco, pide ayuda antes de cambiar el modo SATA en el BIOS: hacerlo mal puede impedir que Windows arranque.",
        "extra": "Si solo quieres probar Linux, una máquina virtual (VirtualBox, o Proxmox como en el servidor del laboratorio) no toca tu disco.",
        "videos": [("Preparar Windows 11 para el dual boot con Ubuntu", yt("EEyIafN5Q9Q")),
                   ("Instalar Ubuntu junto a Windows 11 (dual boot paso a paso)", yt("DCc4-57Jhug")),
                   ("Ubuntu 24.04 y Windows 11 en dual boot: guía completa", yt("5Yre3OnMUws"))],
    },
    {
        "id": "rescate",
        "nombre": "Respaldar y rescatar tu información",
        "resumen": "Lo mejor es respaldar antes. Si el equipo ya falló, muchas veces todavía se puede sacar la información.",
        "antes": [
            "Un disco externo o USB con espacio suficiente, distinto del disco con problemas.",
            "Otra PC para crear el USB de Ubuntu.",
            "Si Windows usa BitLocker, la clave de recuperación de 48 dígitos.",
        ],
        "pasos": [
            ("Previene con la regla 3-2-1", "Guarda 3 copias de lo importante, en 2 tipos de medio distintos y 1 fuera de casa (por ejemplo, en la nube). En Windows puedes usar Historial de archivos u OneDrive."),
            ("Haz una copia completa del disco", "Clonezilla crea una imagen o clona un disco entero en otro. Arrancas desde un USB y sigues el asistente; el destino debe ser un disco aparte."),
            ("Si el equipo falla, apágalo", "Si el disco hace clics o el BIOS no lo detecta, no insistas: necesita un laboratorio profesional. Cada intento puede empeorar el daño."),
            ("Arranca Ubuntu desde un USB", "Elige “Try Ubuntu”. Abre Archivos: el disco de Windows aparece en la barra lateral. Si está cifrado con BitLocker, pedirá la clave de recuperación."),
            ("Copia tus carpetas", "Pasa Documentos, Escritorio e Imágenes al disco externo. Luego comprueba que los archivos abren correctamente."),
            ("Si faltan archivos o la partición se perdió", "No escribas nada en ese disco. Instala las herramientas con <code>sudo apt install testdisk</code> y usa <code>sudo testdisk</code> para particiones perdidas o <code>sudo photorec</code> para recuperar archivos. Guarda lo recuperado en otro disco."),
            ("Si el disco falla a ratos", "Usa ddrescue (<code>sudo apt install gddrescue</code>) para copiarlo a una imagen antes de intentar cualquier otra cosa."),
            ("Repara después de copiar", "Solo cuando tus archivos estén a salvo, repara o reinstala el sistema."),
        ],
        "cuidado": "No reinstales, formatees ni ejecutes CHKDSK antes de copiar tus archivos. Cada escritura en el disco puede destruir justo lo que quieres salvar.",
        "videos": [("Clonezilla: copia exacta de tu disco, paso a paso", yt("J03761L-02k")),
                   ("Backup completo de tu PC con Clonezilla (imagen de disco)", yt("NkX078iWtrk")),
                   ("Recuperar archivos con TestDisk y PhotoRec", yt("9A8nJm7ql1s")),
                   ("Recuperar archivos con PhotoRec en Ubuntu", yt("MDb8miHGl6Q")),
                   ("Sacar tus archivos de Windows con un Linux en USB (en inglés)", yt("KVnuW0z5l20"))],
    },
    {
        "id": "particiones",
        "nombre": "Particionar discos",
        "resumen": "Dividir un disco en secciones independientes para ordenar datos o instalar varios sistemas.",
        "tabla": {
            "cabecera": ["Concepto", "Qué es", "Cuándo se usa"],
            "filas": [
                ("GPT", "Tabla moderna de particiones; admite discos de más de 2 TB y hasta 128 particiones", "PCs con UEFI; es lo recomendado hoy"),
                ("MBR", "Tabla antigua; máximo 4 particiones primarias y discos de hasta 2 TB", "PCs viejas con BIOS clásico"),
                ("NTFS", "Sistema de archivos de Windows", "Discos de Windows"),
                ("ext4", "Sistema de archivos habitual de Linux", "Discos de Linux"),
                ("exFAT / FAT32", "Sistemas compatibles con Windows, Linux y macOS", "USB y discos para intercambiar archivos"),
            ],
        },
        "antes": [
            "Copia de seguridad de lo importante.",
            "Equipo conectado a la corriente (laptop con cargador).",
            "En Windows se usa Administración de discos; en Linux, GParted.",
        ],
        "pasos": [
            ("Abre Administración de discos", "Clic derecho en el botón Inicio y elige Administración de discos."),
            ("Identifica el disco correcto", "En el panel inferior busca Disco 0, Disco 1, etc. Confirma por tamaño que estás sobre el disco que quieres."),
            ("Crea espacio", "Clic derecho en la partición y Reducir volumen. Indica cuántos MB liberar. Aparece un bloque “No asignado”."),
            ("Crea la partición nueva", "Clic derecho en el espacio no asignado, Nuevo volumen simple. Elige tamaño, letra, formato NTFS y una etiqueta. Finaliza."),
            ("Amplía si hace falta", "Clic derecho en la partición y Extender volumen. Solo funciona si hay espacio sin asignar justo a su derecha."),
            ("En Linux, abre GParted", "Instálalo con <code>sudo apt install gparted</code> o arranca GParted Live desde USB. Elige el disco arriba a la derecha."),
            ("Redimensiona o crea particiones", "Clic derecho en una partición y Redimensionar/Mover; en el espacio sin asignar, Nueva (sistema ext4 para Linux). Las particiones montadas hay que desmontarlas primero."),
            ("Aplica los cambios", "Pulsa el botón verde de Aplicar. No interrumpas el proceso ni apagues el equipo."),
        ],
        "cuidado": "Reducir, mover o formatear mal una partición puede borrar datos. Formatear elimina todo el contenido. Verifica dos veces el disco antes de aplicar.",
        "videos": [("Particionar un disco en Windows 11: crear, reducir y ampliar", yt("2rK4du8ZKjI")),
                   ("Cómo crear una nueva partición en Windows 11", yt("SPHhLByZLdY")),
                   ("Redimensionar y mover particiones con GParted (Ubuntu)", yt("XHB_Y5t2JV4")),
                   ("Gestionar particiones con GParted desde un USB live", yt("KJLFMTD6V6U"))],
    },
]
