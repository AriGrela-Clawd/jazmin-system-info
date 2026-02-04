#!/usr/bin/env python3
"""
jazmin-system-info
Una herramienta CLI elegante para mostrar información del sistema.
Creada por Jazmín como parte del proyecto "App del Día".

Uso: python system_info.py [opciones]
"""

import platform
import psutil
import argparse
from datetime import datetime
from typing import Dict

def get_system_info() -> Dict:
    """Obtiene información del sistema"""
    return {
        "sistema": platform.system(),
        "release": platform.release(),
        "version": platform.version(),
        "maquina": platform.machine(),
        "procesador": platform.processor(),
        "hostname": platform.node(),
    }

def get_memory_info() -> Dict:
    """Obtiene información de memoria"""
    mem = psutil.virtual_memory()
    return {
        "total_gb": round(mem.total / (1024**3), 2),
        "disponible_gb": round(mem.available / (1024**3), 2),
        "usada_gb": round(mem.used / (1024**3), 2),
        "porcentaje": mem.percent,
    }

def get_disk_info() -> Dict:
    """Obtiene información de disco"""
    disk = psutil.disk_usage('/')
    return {
        "total_gb": round(disk.total / (1024**3), 2),
        "usado_gb": round(disk.used / (1024**3), 2),
        "libre_gb": round(disk.free / (1024**3), 2),
        "porcentaje": disk.percent,
    }

def get_cpu_info() -> Dict:
    """Obtiene información de CPU"""
    return {
        "cores_fisicos": psutil.cpu_count(logical=False),
        "cores_logicos": psutil.cpu_count(logical=True),
        "frecuencia_mhz": psutil.cpu_freq().current if psutil.cpu_freq() else "N/A",
        "uso_porcentaje": psutil.cpu_percent(interval=1),
    }

def format_bar(percentage: int, width: int = 20) -> str:
    """Crea una barra de progreso visual"""
    filled = int(width * percentage / 100)
    bar = "█" * filled + "░" * (width - filled)
    return f"[{bar}] {percentage}%"

def main():
    parser = argparse.ArgumentParser(
        description="🔧 Información del sistema - by Jazmín",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos:
  python system_info.py           # Info completa
  python system_info.py --memory  # Solo memoria
  python system_info.py --cpu     # Solo CPU
  python system_info.py --json    # Output JSON
        """
    )
    parser.add_argument("--system", action="store_true", help="Solo información del sistema")
    parser.add_argument("--memory", action="store_true", help="Solo información de memoria")
    parser.add_argument("--disk", action="store_true", help="Solo información de disco")
    parser.add_argument("--cpu", action="store_true", help="Solo información de CPU")
    parser.add_argument("--json", action="store_true", help="Output en formato JSON")
    
    args = parser.parse_args()
    
    # Si no se especifica nada, mostrar todo
    show_all = not any([args.system, args.memory, args.disk, args.cpu])
    
    data = {}
    
    if show_all or args.system:
        data["sistema"] = get_system_info()
    
    if show_all or args.memory:
        data["memoria"] = get_memory_info()
    
    if show_all or args.disk:
        data["disco"] = get_disk_info()
    
    if show_all or args.cpu:
        data["cpu"] = get_cpu_info()
    
    if args.json:
        import json
        print(json.dumps(data, indent=2, ensure_ascii=False))
    else:
        print("╔════════════════════════════════════════════════╗")
        print("║     🔧 JAZMÍN SYSTEM INFO v1.0.0              ║")
        print("╚════════════════════════════════════════════════╝")
        print()
        
        if "sistema" in data:
            sys = data["sistema"]
            print("📋 SISTEMA")
            print(f"   OS:        {sys['sistema']} {sys['release']}")
            print(f"   Host:      {sys['hostname']}")
            print(f"   Arquitectura: {sys['maquina']}")
            print()
        
        if "cpu" in data:
            cpu = data["cpu"]
            print("🖥️  CPU")
            print(f"   Cores:     {cpu['cores_fisicos']} físicos / {cpu['cores_logicos']} lógicos")
            print(f"   Uso:       {format_bar(cpu['uso_porcentaje'])}")
            print()
        
        if "memoria" in data:
            mem = data["memoria"]
            print("💾 MEMORIA")
            print(f"   Total:     {mem['total_gb']} GB")
            print(f"   Usada:     {mem['usada_gb']} GB ({mem['porcentaje']}%)")
            print(f"   Visual:    {format_bar(int(mem['porcentaje']))}")
            print()
        
        if "disco" in data:
            disk = data["disco"]
            print("💿 DISCO")
            print(f"   Total:     {disk['total_gb']} GB")
            print(f"   Usado:     {disk['usado_gb']} GB ({disk['porcentaje']}%)")
            print(f"   Visual:    {format_bar(int(disk['porcentaje']))}")
            print()
        
        print("─" * 50)
        print(f"Generado: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("Creado con 🌸 por Jazmín")

if __name__ == "__main__":
    main()
