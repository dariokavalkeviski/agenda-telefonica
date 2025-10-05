"""
Arquivo de controle de versão da Agenda Telefônica
"""

# Versão atual da aplicação
VERSION = "1.0.0"

# Informações da versão
VERSION_INFO = {
    "major": 1,
    "minor": 0,
    "patch": 0,
    "release": "stable",
    "build_date": "2024-01-01"
}

def get_version_string():
    """Retorna a string da versão formatada"""
    return f"v{VERSION}"

def get_version_info():
    """Retorna informações detalhadas da versão"""
    return VERSION_INFO

def get_full_version_info():
    """Retorna informações completas da versão"""
    return f"Agenda Telefônica {get_version_string()} ({VERSION_INFO['release']})" 