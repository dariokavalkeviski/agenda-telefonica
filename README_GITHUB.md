# 📞 Agenda Telefônica - Gerenciador de Contatos Desktop

> Uma aplicação desktop moderna e intuitiva para gerenciar contatos telefônicos, desenvolvida em Python com interface gráfica Tkinter. Inclui executável standalone para distribuição fácil.

[![Python](https://img.shields.io/badge/Python-3.6+-blue.svg)](https://python.org)
[![Tkinter](https://img.shields.io/badge/GUI-Tkinter-green.svg)](https://docs.python.org/3/library/tkinter.html)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Version](https://img.shields.io/badge/Version-1.0.0-brightgreen.svg)](version.py)

## 🎯 **Descrição**

A **Agenda Telefônica** é uma aplicação desktop completa para gerenciamento de contatos telefônicos, oferecendo uma interface moderna e intuitiva. Desenvolvida em Python com Tkinter, proporciona uma experiência de usuário fluida com funcionalidades avançadas de busca, validação e persistência de dados.

### 🌟 **Destaques**

- ✅ **Executável Standalone** - Funciona sem necessidade de instalar Python
- ✅ **Interface Moderna** - Design limpo com widgets ttk
- ✅ **Busca Inteligente** - Filtro em tempo real por nome ou telefone
- ✅ **Validação Robusta** - Verificação automática de dados
- ✅ **Persistência Automática** - Salvamento automático em CSV
- ✅ **Importação/Exportação** - Compatibilidade com arquivos CSV
- ✅ **Executável Otimizado** - Sistema de caminhos inteligente

## ✨ **Funcionalidades**

### 🔧 **Operações Básicas**
- **➕ Adicionar Contatos** - Cadastro com validação automática
- **✏️ Editar Contatos** - Atualização de informações existentes
- **🗑️ Remover Contatos** - Exclusão com confirmação de segurança
- **📋 Listar Contatos** - Visualização em tabela organizada

### 🔍 **Recursos Avançados**
- **🔎 Busca em Tempo Real** - Filtro instantâneo por nome ou telefone
- **✅ Validação Inteligente** - Verificação de formato e duplicatas
- **📱 Formatação Automática** - Telefones exibidos como (11) 99999-9999
- **💾 Persistência Automática** - Salvamento automático em CSV
- **📤📥 Importação/Exportação** - Compatibilidade com arquivos CSV externos

### 🎨 **Interface & UX**
- **🎯 Design Responsivo** - Adapta-se ao tamanho da janela
- **🔗 Navegação por Teclado** - Suporte a Enter para confirmar
- **📊 Barra de Status** - Feedback em tempo real das operações
- **🧹 Limpeza Automática** - Campos são limpos após operações
- **⚠️ Tratamento de Erros** - Mensagens claras e informativas

## 🚀 **Instalação e Uso**

### **Método 1: Executável (Recomendado)**
```bash
# Baixar o executável da pasta dist/
# Executar: Agenda Telefônica.exe
# Funciona sem instalar Python!
```

### **Método 2: Código Fonte**
```bash
# Clone o repositório
git clone https://github.com/seu-usuario/agenda-tefonica.git
cd agenda-tefonica

# Instale as dependências (opcional)
pip install -r requirements.txt

# Execute o programa
python agenda.py
```

### **Método 3: Criar Executável**
```bash
# Execute o script de criação automática
python criar_executavel.py

# Ou manualmente
pip install pyinstaller
pyinstaller --onefile --windowed --name "Agenda Telefônica" agenda.py
```

## 📋 **Validações Implementadas**

### **Nome**
- ✅ Mínimo de 2 caracteres
- ✅ Não pode estar vazio
- ✅ Verificação de duplicatas

### **Telefone**
- ✅ Entre 8 e 11 dígitos
- ✅ Aceita apenas números
- ✅ Formatação automática: (11) 99999-9999
- ✅ Remoção automática de caracteres especiais

## 💾 **Armazenamento**

### **Sistema Inteligente de Caminhos**
- **Script Python**: Salva em `./contatos.csv`
- **Executável**: Salva na pasta do executável
- **Detecção Automática**: Funciona em ambos os modos

### **Formato CSV**
```csv
Nome,Telefone
João Silva,11999999999
Maria Santos,11888888888
Pedro Oliveira,11777777777
```

## 🛠️ **Tecnologias Utilizadas**

- **🐍 Python 3.6+** - Linguagem principal
- **🖼️ Tkinter** - Interface gráfica nativa
- **🎨 ttk** - Widgets modernos e temáticos
- **📄 CSV** - Manipulação de arquivos de dados
- **🔍 Regex** - Validação e formatação de telefones
- **📦 PyInstaller** - Criação de executáveis standalone

## 🔧 **Melhorias Implementadas**

### **Interface & Usabilidade**
- ✅ Interface moderna com ttk widgets
- ✅ Layout responsivo e organizado
- ✅ Ícones intuitivos nos botões
- ✅ Barra de status informativa
- ✅ Tabela interativa com scroll
- ✅ Navegação por teclado (Enter)
- ✅ Limpeza automática de campos
- ✅ Feedback visual das operações

### **Funcionalidades**
- ✅ Busca em tempo real
- ✅ Validação robusta de dados
- ✅ Formatação automática de telefones
- ✅ Persistência automática de dados
- ✅ Importação/exportação de CSV
- ✅ Confirmação para exclusão
- ✅ Tratamento de erros robusto

### **Sistema de Executável**
- ✅ Detecção automática de modo (script vs executável)
- ✅ Caminhos de arquivo inteligentes
- ✅ Executável standalone sem dependências
- ✅ Scripts automatizados para criação e teste
- ✅ Documentação completa para executável

## 📊 **Estrutura do Projeto**

```
agenda-tefonica/
├── 📁 dist/                          # Executável gerado
│   ├── Agenda Telefônica.exe         # Executável principal
│   └── contatos.csv                  # Dados salvos automaticamente
├── 📄 agenda.py                      # Código principal
├── 📄 version.py                     # Controle de versão
├── 📄 criar_executavel.py            # Script para criar executável
├── 📄 testar_executavel.py           # Script para testar executável
├── 📄 popular_contatos.py            # Script para dados de exemplo
├── 📄 test_agenda.py                 # Testes unitários
├── 📄 requirements.txt               # Dependências
├── 📄 README.md                      # Documentação principal
├── 📄 EXECUTAVEL_README.md           # Guia do executável
└── 📄 README_GITHUB.md               # Este arquivo
```

## 🧪 **Testes**

```bash
# Executar testes unitários
python test_agenda.py

# Testar executável
python testar_executavel.py

# Popular com dados de exemplo
python popular_contatos.py
```

## 📝 **Próximas Melhorias**

- [ ] **🎨 Temas Visuais** - Múltiplos temas personalizáveis
- [ ] **📂 Categorização** - Contatos por categoria (família, trabalho, etc.)
- [ ] **⭐ Favoritos** - Sistema de contatos favoritos
- [ ] **☁️ Sincronização** - Integração com serviços de nuvem
- [ ] **📞 Histórico** - Histórico de chamadas e interações
- [ ] **📷 Fotos** - Suporte a fotos de perfil
- [ ] **📝 Notas** - Observações por contato
- [ ] **🔢 Múltiplos Números** - Vários telefones por contato
- [ ] **📅 Agenda** - Integração com calendário
- [ ] **🔄 Backup Automático** - Backup automático dos dados

## 📋 **Histórico de Versões**

### **v1.0.0** (2024) - Versão Estável
- ✅ Interface moderna com ttk widgets
- ✅ Gerenciamento completo de contatos
- ✅ Busca inteligente em tempo real
- ✅ Validação robusta de dados
- ✅ Formatação automática de telefones
- ✅ Persistência automática em CSV
- ✅ Importação/exportação de arquivos CSV
- ✅ Menu completo com opções
- ✅ Janela "Sobre" com informações
- ✅ Barra de status informativa
- ✅ **Executável standalone funcional**
- ✅ **Sistema de caminhos inteligente**
- ✅ **Scripts automatizados para executável**

## 🤝 **Contribuição**

Contribuições são bem-vindas! Sinta-se à vontade para:

- 🐛 **Reportar bugs** através de Issues
- 💡 **Sugerir melhorias** via Pull Requests
- 📖 **Melhorar documentação**
- 🧪 **Adicionar testes**
- ⭐ **Dar uma estrela** no repositório

### **Como Contribuir**
1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📄 **Licença**

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## 🙏 **Agradecimentos**

- Comunidade Python por ferramentas incríveis
- Desenvolvedores do Tkinter por uma GUI nativa
- Contribuidores do PyInstaller por facilitar distribuição
- Todos os testadores e usuários que forneceram feedback

---

<div align="center">

**📞 Agenda Telefônica - Desenvolvido com ❤️ em Python**

[![GitHub stars](https://img.shields.io/github/stars/seu-usuario/agenda-tefonica?style=social)](https://github.com/seu-usuario/agenda-tefonica)
[![GitHub forks](https://img.shields.io/github/forks/seu-usuario/agenda-tefonica?style=social)](https://github.com/seu-usuario/agenda-tefonica/network)

</div>
