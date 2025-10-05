#!/usr/bin/env python3
"""
Teste simples para verificar se a agenda telefônica inicia corretamente
"""

import sys
import os

def test_import():
    """Testa se o módulo pode ser importado sem erros"""
    try:
        import agenda
        print("✅ Importação do módulo agenda.py bem-sucedida")
        return True
    except Exception as e:
        print(f"❌ Erro ao importar agenda.py: {e}")
        return False

def test_class_creation():
    """Testa se a classe pode ser instanciada sem erros"""
    try:
        import agenda
        # Cria uma instância da classe
        app = agenda.AgendaTelefonica()
        print("✅ Instanciação da classe AgendaTelefonica bem-sucedida")
        return True
    except Exception as e:
        print(f"❌ Erro ao criar instância da classe: {e}")
        return False

def test_csv_operations():
    """Testa operações básicas com CSV"""
    try:
        import csv
        import os
        
        # Testa criação de arquivo CSV
        test_file = "test_contatos.csv"
        with open(test_file, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(["Nome", "Telefone"])
            writer.writerow(["Teste", "11999999999"])
        
        # Testa leitura do arquivo CSV
        with open(test_file, 'r', newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                print(f"✅ Leitura CSV: {row['Nome']} - {row['Telefone']}")
        
        # Remove arquivo de teste
        os.remove(test_file)
        print("✅ Operações CSV funcionando corretamente")
        return True
    except Exception as e:
        print(f"❌ Erro nas operações CSV: {e}")
        return False

def main():
    """Executa todos os testes"""
    print("🧪 Iniciando testes da Agenda Telefônica...")
    print("=" * 50)
    
    tests = [
        ("Importação do módulo", test_import),
        ("Criação da classe", test_class_creation),
        ("Operações CSV", test_csv_operations)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n🔍 Testando: {test_name}")
        if test_func():
            passed += 1
        else:
            print(f"❌ Teste '{test_name}' falhou")
    
    print("\n" + "=" * 50)
    print(f"📊 Resultados: {passed}/{total} testes passaram")
    
    if passed == total:
        print("🎉 Todos os testes passaram! A aplicação deve funcionar corretamente.")
        return True
    else:
        print("⚠️ Alguns testes falharam. Verifique os erros acima.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 