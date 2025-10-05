#!/usr/bin/env python3
"""
Script para testar o executável da Agenda Telefônica
"""

import os
import sys
import subprocess
import time

def testar_executavel():
    """Testa o executável da agenda"""
    
    executavel_path = os.path.join("dist", "Agenda Telefônica.exe")
    
    if not os.path.exists(executavel_path):
        print("❌ Executável não encontrado!")
        print(f"Procurando em: {os.path.abspath(executavel_path)}")
        return False
    
    print(f"✅ Executável encontrado: {os.path.abspath(executavel_path)}")
    
    # Verificar se o arquivo CSV será criado no diretório correto
    csv_path = os.path.join("dist", "contatos.csv")
    print(f"📄 Arquivo CSV será criado em: {os.path.abspath(csv_path)}")
    
    print("\n🧪 Testando execução do programa...")
    
    try:
        # Executar o programa em modo de teste (será fechado automaticamente)
        processo = subprocess.Popen([executavel_path], 
                                  stdout=subprocess.PIPE, 
                                  stderr=subprocess.PIPE)
        
        print("✅ Programa iniciado com sucesso!")
        print("📝 Verifique se a interface gráfica abriu corretamente")
        print("📝 Tente adicionar um contato para testar o salvamento")
        
        # Aguardar um pouco e depois fechar
        time.sleep(2)
        processo.terminate()
        
        return True
        
    except Exception as e:
        print(f"❌ Erro ao executar: {e}")
        return False

def verificar_arquivos():
    """Verifica se todos os arquivos necessários estão presentes"""
    print("🔍 Verificando arquivos necessários...")
    
    arquivos_necessarios = [
        "agenda.py",
        "version.py"
    ]
    
    arquivos_opcionais = [
        "contatos.csv",
        "contatos_exemplo.csv"
    ]
    
    todos_ok = True
    
    for arquivo in arquivos_necessarios:
        if os.path.exists(arquivo):
            print(f"✅ {arquivo} - OK")
        else:
            print(f"❌ {arquivo} - FALTANDO")
            todos_ok = False
    
    for arquivo in arquivos_opcionais:
        if os.path.exists(arquivo):
            print(f"📄 {arquivo} - Presente")
        else:
            print(f"⚠️ {arquivo} - Não encontrado (opcional)")
    
    return todos_ok

def main():
    """Função principal"""
    print("🧪 Testando executável da Agenda Telefônica")
    print("=" * 50)
    
    if not verificar_arquivos():
        print("\n❌ Arquivos necessários não encontrados!")
        return 1
    
    if testar_executavel():
        print("\n✅ Teste concluído com sucesso!")
        print("\n📋 Instruções para teste manual:")
        print("1. Execute o arquivo 'Agenda Telefônica.exe' na pasta dist")
        print("2. Tente adicionar um contato")
        print("3. Verifique se o arquivo contatos.csv foi criado na pasta dist")
        print("4. Feche e reabra o programa para ver se o contato foi salvo")
    else:
        print("\n❌ Teste falhou!")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
