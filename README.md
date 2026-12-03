# Banca Electrónica

[![Tests](https://github.com/dsotohe/banca-electronica/actions/workflows/tests.yml/badge.svg)](https://github.com/dsotohe/banca-electronica/actions/workflows/tests.yml)

Sistema de gestión de cuentas bancarias con registro de movimientos, control de sesiones y persistencia en Excel. Desarrollado en Python como proyecto de portafolio para Desarrollador Junior / Application Support.

## Características

- 🔐 Autenticación de usuarios (usuario + contraseña)
- 💰 Depósitos y retiros con validación de saldo
- 📊 Registro de movimientos con fecha y hora
- 💾 Persistencia de datos en archivos Excel
- 🕒 Registro de sesiones (inicio y cierre)
- 🖥️ Interfaz de línea de comandos (CLI) con menú interactivo
- 🧪 Tests unitarios incluidos

## Instalación

```bash
# Clonar el repositorio
git clone https://github.com/dsotohe/banca-electronica.git
cd banca-electronica

# Crear entorno virtual (recomendado)
python -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Generar el Excel de ejemplo (solo la primera vez)
python data/generar_ejemplo.py
```

## Uso

```bash
python src/main.py
```

Sigue las instrucciones en pantalla para autenticarte y realizar operaciones bancarias.

## Estructura del proyecto

```
banca-electronica/
├── src/
│   ├── models/        # Modelos de datos (Persona, Cliente)
│   ├── services/      # Servicios (Excel, sesiones, seguridad)
│   ├── ui/            # Interfaz de usuario (menú CLI)
│   └── main.py        # Punto de entrada
├── tests/             # Tests unitarios
├── config/            # Configuración externa
├── data/              # Datos de ejemplo
└── docs/              # Documentación técnica
```

## Configuración

`config/settings.json` controla el comportamiento sin tocar el código (si falta o no es válido, se usan valores por defecto):

| Clave | Descripción |
|---|---|
| `app_name`, `version` | Nombre y versión que se muestran en la interfaz |
| `excel_file` | Excel de datos (un nombre simple se busca en `data/`) |
| `sheets.movimientos`, `sheets.sesiones` | Hojas donde se registran movimientos y sesiones |
| `ui.use_colors` | Activa o desactiva los colores de la terminal |
| `ui.clear_screen` | Limpia la pantalla entre menús |

## Usuarios de ejemplo

Al correr `python data/generar_ejemplo.py` se crea el Excel a partir del CSV (datos ficticios de demostración). Las contraseñas se guardan en el Excel con hash PBKDF2-SHA256 y sal, nunca en texto plano.

| Usuario | Contraseña |
|---|---|
| juan.perez | clave123 |
| maria.lopez | pass456 |
| carlos.ruiz | abc789 |

## Tecnologías

- Python 3.12+ (probado en CI con 3.12 y 3.13)
- pandas — manipulación de datos y Excel
- openpyxl — lectura/escritura de archivos Excel
- colorama — colores en terminal

## Autor

Desarrollado por **Daniel Soto Heredia** — Desarrollador Junior / Application Support

🔗 [GitHub](https://github.com/dsotohe)

## Licencia

MIT