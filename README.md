# 📞 Agenda Telefônica - Gerenciador de Contatos

Uma aplicação desktop moderna para gerenciar contatos telefônicos, desenvolvida em Python com interface gráfica Tkinter.

**Versão atual:** v1.0.0

## ✨ Funcionalidades

### 🔧 Funcionalidades Básicas
- **Adicionar Contatos**: Cadastrar novos contatos com nome e telefone
- **Editar Contatos**: Atualizar informações de contatos existentes
- **Remover Contatos**: Excluir contatos com confirmação
- **Listar Contatos**: Visualizar todos os contatos em uma tabela organizada

### 🔍 Funcionalidades Avançadas
- **Busca Inteligente**: Buscar contatos por nome ou telefone em tempo real
- **Validação de Dados**: Validação automática de nomes e telefones
- **Formatação Automática**: Telefones são formatados automaticamente para exibição
- **Persistência de Dados**: Contatos são salvos automaticamente em arquivo CSV
- **Importação/Exportação**: Importar e exportar contatos de/para arquivos CSV

### 🎨 Interface Moderna
- **Design Responsivo**: Interface que se adapta ao tamanho da janela
- **Organização Visual**: Interface dividida em seções lógicas
- **Ícones Intuitivos**: Botões com ícones para melhor usabilidade
- **Barra de Status**: Feedback em tempo real das operações
- **Tabela Interativa**: Lista de contatos com scroll e seleção

## 🚀 Como Usar

### Instalação
1. Certifique-se de ter Python 3.6+ instalado
2. Clone ou baixe o projeto
3. Execute o arquivo principal:

```bash
python agenda.py
```

### Uso Básico
1. **Adicionar Contato**: 
   - Digite o nome e telefone nos campos
   - Clique em "➕ Adicionar" ou pressione Enter

2. **Editar Contato**:
   - Clique em um contato na lista para carregar nos campos
   - Modifique os dados e clique em "✏️ Atualizar"

3. **Remover Contato**:
   - Selecione o contato e clique em "🗑️ Remover"
   - Confirme a exclusão

4. **Buscar Contatos**:
   - Digite no campo de busca para filtrar em tempo real
   - A busca funciona por nome ou telefone

### Funcionalidades Avançadas
- **Exportar CSV**: Salve seus contatos em um arquivo CSV personalizado
- **Importar CSV**: Carregue contatos de outros arquivos CSV
- **Limpar Campos**: Use o botão "🧹 Limpar" para limpar os campos de entrada

## 📋 Validações

### Nome
- Mínimo de 2 caracteres
- Não pode estar vazio

### Telefone
- Entre 8 e 11 dígitos
- Aceita apenas números (caracteres especiais são removidos automaticamente)
- Formatação automática para exibição: (11) 99999-9999

## 💾 Armazenamento

Os contatos são salvos automaticamente no arquivo `contatos.csv` no mesmo diretório da aplicação. O arquivo é criado automaticamente na primeira execução.

### Formato do CSV
```csv
Nome,Telefone
João Silva,11999999999
Maria Santos,11888888888
```

## 🛠️ Tecnologias Utilizadas

- **Python 3.6+**: Linguagem principal
- **Tkinter**: Interface gráfica
- **ttk**: Widgets modernos
- **CSV**: Manipulação de arquivos
- **Regex**: Validação e formatação de telefones

## 🔧 Melhorias Implementadas

### Interface
- ✅ Interface moderna com ttk widgets
- ✅ Layout responsivo e organizado
- ✅ Ícones intuitivos nos botões
- ✅ Barra de status informativa
- ✅ Tabela interativa com scroll

### Funcionalidades
- ✅ Busca em tempo real
- ✅ Validação robusta de dados
- ✅ Formatação automática de telefones
- ✅ Persistência automática de dados
- ✅ Importação/exportação de CSV
- ✅ Confirmação para exclusão

### Usabilidade
- ✅ Navegação por teclado (Enter para confirmar)
- ✅ Seleção de contatos na lista
- ✅ Limpeza automática de campos
- ✅ Feedback visual das operações
- ✅ Tratamento de erros robusto

## 📝 Próximas Melhorias Sugeridas

- [ ] Categorização de contatos (família, trabalho, etc.)
- [ ] Favoritos e contatos recentes
- [ ] Backup automático
- [ ] Sincronização com serviços de nuvem
- [ ] Histórico de chamadas
- [ ] Integração com agenda de compromissos
- [ ] Temas visuais personalizáveis
- [ ] Suporte a múltiplos números por contato
- [ ] Fotos de perfil dos contatos
- [ ] Notas e observações por contato

## 📋 Histórico de Versões

### v1.0.0 (2024-01-01) - Versão Inicial
- ✅ Interface moderna com ttk widgets
- ✅ Gerenciamento completo de contatos (adicionar, editar, remover)
- ✅ Busca inteligente em tempo real
- ✅ Validação robusta de dados
- ✅ Formatação automática de telefones
- ✅ Persistência automática em CSV
- ✅ Importação/exportação de arquivos CSV
- ✅ Menu com opções de arquivo e ajuda
- ✅ Janela "Sobre" com informações da versão
- ✅ Barra de status informativa
- ✅ Interface responsiva e organizada

## 🤝 Contribuição

Sinta-se à vontade para contribuir com melhorias, correções de bugs ou novas funcionalidades!

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo LICENSE para mais detalhes.

---

**Desenvolvido com ❤️ em Python** 