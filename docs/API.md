# Documentación Técnica — Banca Electrónica

## Arquitectura

El proyecto sigue una arquitectura en capas separando responsabilidades:

```
src/
├── models/      # Capa de datos y lógica de negocio
├── services/    # Capa de servicios (persistencia, sesiones)
├── ui/          # Capa de presentación (CLI)
└── main.py      # Orquestador principal
```

## Modelos

### Persona
Clase base con `nombre` y `apellido`. Método `nombre_completo()`.

### Cliente(Persona)
Extiende Persona con funcionalidad bancaria:
- `numero_de_cta`: número de cuenta
- `balance`: saldo actual
- `movimientos`: lista de movimientos realizados
- `depositar(valor)`: deposita fondos, retorna dict con resultado
- `retirar(valor)`: retira fondos si hay saldo, retorna dict con resultado
- `verificar(valor)`: verifica si hay fondos suficientes

## Servicios

### ExcelService
Gestiona persistencia en archivos Excel:
- `guardar_movimiento(movimiento, hoja)`
- `guardar_sesion(usuario, cuenta, inicio, fin, hoja)`
- `leer_usuarios(hoja)`
- `actualizar_balance_usuario(usuario_id, balance, hoja)`

### SesionService
Gestiona ciclo de vida de sesiones:
- `iniciar(cliente)`: registra inicio de sesión
- `cerrar(cliente)`: registra cierre de sesión

### Configuración (`configuracion.py`)
- `cargar_config(ruta=None)`: lee `config/settings.json` y lo completa con valores por defecto
- `ruta_excel(config)`: resuelve la ruta del Excel (nombre simple → `data/`)

### Seguridad (`services/seguridad.py`)
- `hashear_password(password)`: devuelve `pbkdf2_sha256$iteraciones$sal$hash` (PBKDF2-SHA256, sal aleatoria)
- `verificar_password(password, almacenado)`: compara en tiempo constante; devuelve `False` ante valores inválidos

Cada sesión ocupa **una sola fila** en la hoja `Sesiones`: `iniciar` la crea y `cerrar` completa `CierreSesion`.

## UI

### MenuUI
Interfaz de línea de comandos:
- `mostrar_encabezado(cliente)`
- `mostrar_menu()`
- `solicitar_opcion()`
- `solicitar_monto(accion)`
- `mostrar_resultado(resultado)`

## Flujo de ejecución

1. `main.py` instancia `BancaApp`
2. `BancaApp.ejecutar()` muestra bienvenida y solicita login
3. `login_desde_excel()` valida credenciales contra el archivo Excel
4. Si es válido, se crea el `Cliente` y se inicia sesión
5. `menu()` muestra el bucle principal con opciones de depósito, retiro, saldo y cierre
6. Cada operación registra su movimiento en Excel

## Dependencias

| Paquete | Uso |
|---------|-----|
| pandas | Lectura/escritura de Excel y manipulación de datos |
| openpyxl | Motor de Excel para pandas |
| colorama | Colores en terminal (CLI) |

## Tests

Ejecutar tests unitarios:

```bash
python -m unittest discover tests/
```

O con pytest:

```bash
pytest tests/ -v
```