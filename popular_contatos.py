#!/usr/bin/env python3
"""
Script para popular o arquivo contatos.csv com dados de exemplo
"""

import csv

def popular_contatos_exemplo():
    """Popula o arquivo contatos.csv com dados de exemplo"""
    
    contatos_exemplo = [
        ["João Silva", "11999999999"],
        ["Maria Santos", "11888888888"],
        ["Pedro Oliveira", "11777777777"],
        ["Ana Costa", "11666666666"],
        ["Carlos Ferreira", "11555555555"],
        ["Lucia Mendes", "11444444444"],
        ["Roberto Almeida", "11333333333"],
        ["Fernanda Lima", "11222222222"],
        ["Marcos Souza", "11111111111"],
        ["Patricia Rocha", "11000000000"]
    ]
    
    try:
        with open('contatos.csv', 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(["Nome", "Telefone"])
            for nome, telefone in contatos_exemplo:
                writer.writerow([nome, telefone])
        
        print("✅ Arquivo contatos.csv populado com sucesso!")
        print(f"📝 Adicionados {len(contatos_exemplo)} contatos de exemplo")
        print("\n📋 Contatos adicionados:")
        for nome, telefone in contatos_exemplo:
            print(f"   • {nome}: {telefone}")
        
        return True
        
    except Exception as e:
        print(f"❌ Erro ao popular arquivo: {e}")
        return False

if __name__ == "__main__":
    print("🔄 Populando arquivo contatos.csv com dados de exemplo...")
    success = popular_contatos_exemplo()
    
    if success:
        print("\n🎉 Pronto! Agora você pode executar a agenda telefônica:")
        print("   python agenda.py")
    else:
        print("\n⚠️ Houve um erro. Verifique as permissões do arquivo.") 