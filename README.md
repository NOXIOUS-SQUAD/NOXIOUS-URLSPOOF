# NOXIOUS URLSPOOF

<p align="center">
  <img src="logo.png" alt="NOXIOUS URLSPOOF Logo" width="400"/>
</p>

Herramienta de spoofing de URLs desarrollada en Python para crear enlaces engañosos con dominios personalizados.

## 📋 Características

- **Spoofing de URLs**: Crea URLs que parecen legítimas pero redirigen a otro destino
- **Acortador de URLs integrado**: Usa is.gd para acortar URLs automáticamente
- **Interfaz en consola**: Menús interactivos con colores y banners
- **Guardado automático**: Guarda los resultados en `spoofing.txt`
- **Compatible con Windows y Linux**

## 🚀 Instalación

### Prerrequisitos
- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### Pasos de instalación

1. **Clona o descarga el repositorio**
```bash
cd NOXIOUS_URLSPOOF
```

2. **Instala las dependencias**
```bash
pip install -r requirements.txt
```

Las dependencias son:
- `requests` - Para peticiones HTTP
- `colorama` - Para colores en la terminal (Windows)
- `rich` - Para salida enriquecida en terminal
- `psutil` - Para información del sistema

## 🎯 Uso

### Ejecutar la herramienta
```bash
python main.py
```

### Flujo de trabajo

1. **Ingresa la URL objetivo** - La URL a la que quieres que redirija el enlace spoof
2. **Elige si acortar la URL** - Opción 01 (Sí) o 02 (No)
3. **Ingresa las palabras clave** - Texto que aparecerá en la URL spoof (ej: "login-verificacion")
4. **Obtén tu URL spoof** - La herramienta generará la URL final
5. **Guarda o repite** - Los resultados se guardan automáticamente en `spoofing.txt`

### Ejemplo

```
URL original: https://malicious-site.com/phishing-page
Palabras: "seguridad-bancaria"
URL spoof generada: https://seguridad-bancaria@is.gd/abc123
```

## 📁 Estructura del proyecto

```
NOXIOUS URLSPOOF/
├── main.py           # Script principal
├── requirements.txt  # Dependencias de Python
├── spoofing.txt      # Archivo de resultados (se crea automáticamente)
├── logo.png          # Logo de la herramienta
└── README.md         # Este archivo
```

## ⚠️ Descargo de responsabilidad

**Esta herramienta es solo para fines educativos y de prueba de seguridad autorizada.**

- El uso de esta herramienta para engañar, estafar o realizar actividades maliciosas es **ilegal**
- Los autores no se hacen responsables del mal uso de esta herramienta
- Úsala solo en entornos controlados y con permiso explícito

## 👨‍💻 Desarrollador

**SCP12**
- Discord: https://discord.gg/rUwVuu9gbW

## 📄 Licencia

Este proyecto es de código abierto. Úsalo responsablemente.
