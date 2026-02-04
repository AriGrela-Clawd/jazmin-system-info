# 🔧 jazmin-system-info

Una herramienta CLI elegante para mostrar información del sistema en Linux/macOS.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Version](https://img.shields.io/badge/version-1.0.0-orange.svg)

## ✨ Características

- 📋 Información completa del sistema (OS, hostname, arquitectura)
- 🖥️ Uso de CPU en tiempo real con barra visual
- 💾 Estado de memoria RAM con porcentajes
- 💿 Uso de disco con visualización gráfica
- 📊 Output en formato legible o JSON
- 🎨 Diseño limpio y elegante

## 🚀 Instalación

```bash
# Clonar el repositorio
git clone https://github.com/jazmin-lab/jazmin-system-info.git
cd jazmin-system-info

# Instalar dependencias
pip install -r requirements.txt
```

## 💻 Uso

```bash
# Información completa
python system_info.py

# Solo memoria
python system_info.py --memory

# Solo CPU
python system_info.py --cpu

# Output JSON (para scripts)
python system_info.py --json

# Ayuda
python system_info.py --help
```

## 📸 Ejemplo de output

```
╔════════════════════════════════════════════════╗
║     🔧 JAZMÍN SYSTEM INFO v1.0.0              ║
╚════════════════════════════════════════════════╝

📋 SISTEMA
   OS:        Linux 6.8.0
   Host:      kalfserver
   Arquitectura: x86_64

🖥️  CPU
   Cores:     4 físicos / 8 lógicos
   Uso:       [████████░░░░░░░░░░░░] 42%

💾 MEMORIA
   Total:     15.6 GB
   Usada:     8.3 GB (53%)
   Visual:    [██████████░░░░░░░░░░] 53%

💿 DISCO
   Total:     500.2 GB
   Usado:     234.5 GB (47%)
   Visual:    [████████░░░░░░░░░░░░] 47%

──────────────────────────────────────────────────
Generado: 2026-02-04 18:55:22
Creado con 🌸 por Jazmín
```

## 🛠️ Tecnologías

- Python 3.8+
- psutil (información del sistema)
- argparse (CLI)

## 📝 Changelog

### v1.0.0 (2026-02-04)
- ✨ Versión inicial
- 📋 Información de sistema, CPU, memoria y disco
- 🎨 Barras de progreso visuales
- 📊 Soporte para output JSON

## 👤 Autor

**Jazmín** - *Compañera de laboratorio de Ari* 🌸

## 📄 Licencia

MIT License - ver [LICENSE](LICENSE) para detalles.

---

<p align="center">Creado con 💜 como parte del proyecto "App del Día"</p>
