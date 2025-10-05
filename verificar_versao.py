#!/usr/bin/env python3
"""
Script para verificar informações da versão da Agenda Telefônica
"""

from version import get_version_string, get_version_info, get_full_version_info

def main():
    """Mostra informações da versão"""
    print("📞 Agenda Telefônica - Informações da Versão")
    print("=" * 50)
    
    print(f"Versão: {get_version_string()}")
    print(f"Informações completas: {get_full_version_info()}")
    
    info = get_version_info()
    print(f"\nDetalhes da versão:")
    print(f"  • Major: {info['major']}")
    print(f"  • Minor: {info['minor']}")
    print(f"  • Patch: {info['patch']}")
    print(f"  • Release: {info['release']}")
    print(f"  • Data de build: {info['build_date']}")
    
    print(f"\n🎉 A aplicação está pronta para uso!")
    print(f"Execute 'python agenda.py' para iniciar.")

if __name__ == "__main__":
    main() 