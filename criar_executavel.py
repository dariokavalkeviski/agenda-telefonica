#!/usr/bin/env python3
"""
Script para criar o executável da Agenda Telefônica
"""

import os
import sys
import subprocess
import shutil

def instalar_pyinstaller():
    """Instala o PyInstaller se não estiver instalado"""
    try:
        import PyInstaller
        print("✅ PyInstaller já está instalado")
        return True
    except ImportError:
        print("📦 Instalando PyInstaller...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
            print("✅ PyInstaller instalado com sucesso")
            return True
        except subprocess.CalledProcessError:
            print("❌ Erro ao instalar PyInstaller")
            return False

def criar_executavel():
    """Cria o executável da agenda"""
    
    # Verificar se o arquivo agenda.py existe
    if not os.path.exists("agenda.py"):
        print("❌ Arquivo agenda.py não encontrado!")
        return False
    
    # Instalar PyInstaller se necessário
    if not instalar_pyinstaller():
        return False
    
    print("🔨 Criando executável...")
    
    # Comando para criar o executável
    comando = [
        "pyinstaller",
        "--onefile",                    # Um único arquivo
        "--windowed",                   # Sem console (GUI)
        "--name=Agenda Telefônica",     # Nome do executável
        "--add-data=contatos.csv;.",    # Incluir arquivo CSV se existir
        "--add-data=contatos_exemplo.csv;.",  # Incluir arquivo de exemplo se existir
        "--clean",                      # Limpar cache anterior
        "agenda.py"
    ]
    
    try:
        # Executar o comando
        subprocess.check_call(comando)
        print("✅ Executável criado com sucesso!")
        
        # Verificar se o executável foi criado
        executavel_path = os.path.join("dist", "Agenda Telefônica.exe")
        if os.path.exists(executavel_path):
            print(f"📁 Executável criado em: {os.path.abspath(executavel_path)}")
            
            # Copiar arquivo CSV para a pasta dist se não foi incluído
            csv_origem = "contatos.csv"
            csv_destino = os.path.join("dist", "contatos.csv")
            if os.path.exists(csv_origem) and not os.path.exists(csv_destino):
                shutil.copy2(csv_origem, csv_destino)
                print("📄 Arquivo CSV copiado para a pasta dist")
            
            return True
        else:
            print("❌ Executável não foi criado")
            return False
            
    except subprocess.CalledProcessError as e:
        print(f"❌ Erro ao criar executável: {e}")
        return False

def limpar_arquivos_temporarios():
    """Remove arquivos temporários criados pelo PyInstaller"""
    pastas_para_remover = ["build", "__pycache__"]
    arquivos_para_remover = ["Agenda Telefônica.spec"]
    
    for pasta in pastas_para_remover:
        if os.path.exists(pasta):
            shutil.rmtree(pasta)
            print(f"🗑️ Pasta {pasta} removida")
    
    for arquivo in arquivos_para_remover:
        if os.path.exists(arquivo):
            os.remove(arquivo)
            print(f"🗑️ Arquivo {arquivo} removido")

def main():
    """Função principal"""
    print("🚀 Criando executável da Agenda Telefônica")
    print("=" * 50)
    
    if criar_executavel():
        print("\n✅ Executável criado com sucesso!")
        print("\n📋 Próximos passos:")
        print("1. Navegue até a pasta 'dist'")
        print("2. Execute 'Agenda Telefônica.exe'")
        print("3. Teste adicionando um contato")
        print("4. O arquivo contatos.csv será criado na mesma pasta do executável")
        
        # Perguntar se quer limpar arquivos temporários
        resposta = input("\n🧹 Deseja limpar arquivos temporários? (s/n): ").lower()
        if resposta in ['s', 'sim', 'y', 'yes']:
            limpar_arquivos_temporarios()
    else:
        print("\n❌ Falha ao criar executável")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
