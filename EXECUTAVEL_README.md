# 📦 Como Criar e Usar o Executável da Agenda Telefônica

## 🚀 Criando o Executável

### Método 1: Script Automático (Recomendado)
```bash
python criar_executavel.py
```

### Método 2: Manual
```bash
# Instalar PyInstaller
pip install pyinstaller

# Criar o executável
pyinstaller --onefile --windowed --name "Agenda Telefônica" --clean agenda.py
```

## 📁 Estrutura Após Criação

Após executar o script, você terá:
```
agenda-tefonica/
├── dist/
│   ├── Agenda Telefônica.exe    # ← Executável principal
│   └── contatos.csv             # ← Arquivo de dados (criado automaticamente)
├── agenda.py                    # ← Código fonte
└── outros arquivos...
```

## 🧪 Testando o Executável

### Teste Automático
```bash
python testar_executavel.py
```

### Teste Manual
1. Navegue até a pasta `dist`
2. Execute `Agenda Telefônica.exe`
3. Tente adicionar um contato
4. Feche o programa
5. Reabra para verificar se o contato foi salvo

## 🔧 Solução de Problemas

### Problema: Contatos não são salvos
**Causa:** O executável não consegue encontrar o arquivo CSV
**Solução:** ✅ **CORRIGIDO** - O código agora detecta automaticamente se está rodando como executável e salva o arquivo no diretório correto.

### Problema: Arquivo CSV não encontrado
**Verificação:**
1. Execute o programa
2. Abra o console (se disponível) para ver onde o arquivo está sendo salvo
3. Verifique se o arquivo `contatos.csv` foi criado na pasta `dist`

### Problema: Interface não abre
**Possíveis causas:**
- Antivírus bloqueando o executável
- Dependências faltando
- Arquivo corrompido

**Soluções:**
1. Adicione exceção no antivírus
2. Recompile o executável
3. Execute como administrador

## 📋 Como Funciona o Sistema de Arquivos

### Quando Executando como Script Python:
```
Caminho do arquivo: ./contatos.csv
```

### Quando Executando como Executável:
```
Caminho do arquivo: [pasta_do_executavel]/contatos.csv
```

O código detecta automaticamente o modo de execução:
```python
if getattr(sys, 'frozen', False):
    # Executável - usa pasta do .exe
    application_path = os.path.dirname(sys.executable)
else:
    # Script - usa pasta do .py
    application_path = os.path.dirname(os.path.abspath(__file__))
```

## 🎯 Criando Atalho na Área de Trabalho

### Método Manual:
1. Clique direito na área de trabalho
2. "Novo" → "Atalho"
3. Procurar: `[pasta_do_projeto]/dist/Agenda Telefônica.exe`
4. Nome: "Agenda Telefônica"

### Método Automático (Windows):
```python
import os
from pathlib import Path

def criar_atalho():
    executavel = Path("dist/Agenda Telefônica.exe").resolve()
    desktop = Path.home() / "Desktop"
    atalho = desktop / "Agenda Telefônica.lnk"
    
    # Código para criar atalho (requer pywin32)
    # ... (implementação completa no script criar_executavel.py)
```

## 📊 Informações do Executável

- **Tamanho:** ~50-100 MB (inclui todas as dependências Python)
- **Compatibilidade:** Windows 10/11
- **Dependências:** Nenhuma (todas incluídas)
- **Arquivo de dados:** `contatos.csv` na mesma pasta do executável

## 🔄 Atualizando o Executável

Para atualizar:
1. Modifique o código em `agenda.py`
2. Execute `python criar_executavel.py` novamente
3. O novo executável será criado na pasta `dist`

## 📞 Suporte

Se encontrar problemas:
1. Verifique se todos os arquivos estão na pasta correta
2. Execute o teste: `python testar_executavel.py`
3. Verifique as mensagens de debug no console
4. Certifique-se de que o antivírus não está bloqueando
