import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import csv
import os
import sys
import re
from typing import Dict, Optional
from version import get_version_string, get_full_version_info

class AgendaTelefonica:
    def __init__(self):
        self.contatos: Dict[str, str] = {}
        # Determinar o caminho correto para o arquivo CSV
        if getattr(sys, 'frozen', False):
            # Se está rodando como executável (PyInstaller)
            application_path = os.path.dirname(sys.executable)
        else:
            # Se está rodando como script Python
            application_path = os.path.dirname(os.path.abspath(__file__))
        
        self.arquivo_csv = os.path.join(application_path, 'contatos.csv')
        
        # Debug: mostrar onde o arquivo será salvo
        print(f"Arquivo CSV será salvo em: {self.arquivo_csv}")
        
        # Configurar janela principal
        self.janela = tk.Tk()
        self.janela.title(f"Agenda Telefônica - Gerenciador de Contatos {get_version_string()}")
        self.janela.geometry("600x700")
        self.janela.resizable(True, True)
        
        # Configurar estilo
        self.configurar_estilo()
        
        # Carregar contatos existentes
        self.carregar_contatos()
        
        # Criar interface
        self.criar_interface()
        
        # Criar menu
        self.criar_menu()
        
        # Centralizar janela
        self.centralizar_janela()

    def configurar_estilo(self):
        """Configura o estilo visual da aplicação"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configurar cores
        self.janela.configure(bg='#f0f0f0')
        
    def centralizar_janela(self):
        """Centraliza a janela na tela"""
        self.janela.update_idletasks()
        width = self.janela.winfo_width()
        height = self.janela.winfo_height()
        x = (self.janela.winfo_screenwidth() // 2) - (width // 2)
        y = (self.janela.winfo_screenheight() // 2) - (height // 2)
        self.janela.geometry(f'{width}x{height}+{x}+{y}')

    def criar_menu(self):
        """Cria o menu da aplicação"""
        menubar = tk.Menu(self.janela)
        self.janela.config(menu=menubar)
        
        # Menu Arquivo
        menu_arquivo = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Arquivo", menu=menu_arquivo)
        menu_arquivo.add_command(label="Importar CSV...", command=self.importar_contatos)
        menu_arquivo.add_command(label="Exportar CSV...", command=self.exportar_contatos)
        menu_arquivo.add_separator()
        menu_arquivo.add_command(label="Sair", command=self.janela.quit)
        
        # Menu Ajuda
        menu_ajuda = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Ajuda", menu=menu_ajuda)
        menu_ajuda.add_command(label="Sobre", command=self.mostrar_sobre)

    def criar_interface(self):
        """Cria toda a interface da aplicação"""
        # Frame principal
        main_frame = ttk.Frame(self.janela, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configurar grid
        self.janela.columnconfigure(0, weight=1)
        self.janela.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Título
        titulo = ttk.Label(main_frame, text=f"📞 Agenda Telefônica {get_version_string()}", 
                          font=('Arial', 16, 'bold'))
        titulo.grid(row=0, column=0, columnspan=3, pady=(0, 5))
        
        # Subtítulo com informações da versão
        subtitulo = ttk.Label(main_frame, text=get_full_version_info(), 
                             font=('Arial', 8), foreground='gray')
        subtitulo.grid(row=1, column=0, columnspan=3, pady=(0, 15))
        
        # Frame para entrada de dados
        self.criar_frame_entrada(main_frame)
        
        # Frame para botões
        self.criar_frame_botoes(main_frame)
        
        # Frame para busca
        self.criar_frame_busca(main_frame)
        
        # Frame para lista de contatos
        self.criar_frame_lista(main_frame)
        
        # Status bar
        self.criar_status_bar(main_frame)

    def criar_frame_entrada(self, parent):
        """Cria o frame para entrada de dados"""
        frame_entrada = ttk.LabelFrame(parent, text="Dados do Contato", padding="10")
        frame_entrada.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        frame_entrada.columnconfigure(1, weight=1)
        
        # Nome
        ttk.Label(frame_entrada, text="Nome:").grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        self.nome_entry = ttk.Entry(frame_entrada, width=30)
        self.nome_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 10))
        self.nome_entry.bind('<Return>', lambda e: self.telefone_entry.focus())
        
        # Telefone
        ttk.Label(frame_entrada, text="Telefone:").grid(row=1, column=0, sticky=tk.W, padx=(0, 10), pady=(10, 0))
        self.telefone_entry = ttk.Entry(frame_entrada, width=30)
        self.telefone_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(0, 10), pady=(10, 0))
        self.telefone_entry.bind('<Return>', lambda e: self.adicionar_contato())

    def criar_frame_botoes(self, parent):
        """Cria o frame para os botões de ação"""
        frame_botoes = ttk.Frame(parent)
        frame_botoes.grid(row=3, column=0, columnspan=3, pady=(0, 10))
        
        # Botões principais
        ttk.Button(frame_botoes, text="➕ Adicionar", 
                  command=self.adicionar_contato, style='Accent.TButton').grid(row=0, column=0, padx=5)
        ttk.Button(frame_botoes, text="✏️ Atualizar", 
                  command=self.atualizar_contato).grid(row=0, column=1, padx=5)
        ttk.Button(frame_botoes, text="🗑️ Remover", 
                  command=self.remover_contato).grid(row=0, column=2, padx=5)
        ttk.Button(frame_botoes, text="🧹 Limpar", 
                  command=self.limpar_campos).grid(row=0, column=3, padx=5)

    def criar_frame_busca(self, parent):
        """Cria o frame para busca de contatos"""
        frame_busca = ttk.LabelFrame(parent, text="Buscar Contato", padding="10")
        frame_busca.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        frame_busca.columnconfigure(1, weight=1)
        
        ttk.Label(frame_busca, text="Buscar:").grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        self.busca_entry = ttk.Entry(frame_busca, width=30)
        self.busca_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 10))
        self.busca_entry.bind('<KeyRelease>', self.buscar_contatos)
        
        ttk.Button(frame_busca, text="🔍 Buscar", 
                  command=self.buscar_contatos).grid(row=0, column=2, padx=(10, 0))

    def criar_frame_lista(self, parent):
        """Cria o frame para a lista de contatos"""
        frame_lista = ttk.LabelFrame(parent, text="Lista de Contatos", padding="10")
        frame_lista.grid(row=5, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        frame_lista.columnconfigure(0, weight=1)
        frame_lista.rowconfigure(0, weight=1)
        parent.rowconfigure(5, weight=1)
        
        # Criar Treeview para lista de contatos
        colunas = ('Nome', 'Telefone')
        self.tree = ttk.Treeview(frame_lista, columns=colunas, show='headings', height=15)
        
        # Configurar colunas
        self.tree.heading('Nome', text='Nome')
        self.tree.heading('Telefone', text='Telefone')
        self.tree.column('Nome', width=200, anchor=tk.W)
        self.tree.column('Telefone', width=150, anchor=tk.W)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(frame_lista, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        # Grid
        self.tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Binding para seleção
        self.tree.bind('<<TreeviewSelect>>', self.selecionar_contato)
        
        # Botões de ação da lista
        frame_acoes = ttk.Frame(frame_lista)
        frame_acoes.grid(row=1, column=0, columnspan=2, pady=(10, 0))
        
        ttk.Button(frame_acoes, text="📋 Listar Todos", 
                  command=self.listar_contatos).grid(row=0, column=0, padx=5)
        ttk.Button(frame_acoes, text="💾 Exportar CSV", 
                  command=self.exportar_contatos).grid(row=0, column=1, padx=5)
        ttk.Button(frame_acoes, text="📁 Importar CSV", 
                  command=self.importar_contatos).grid(row=0, column=2, padx=5)

    def criar_status_bar(self, parent):
        """Cria a barra de status"""
        self.status_var = tk.StringVar()
        self.status_var.set("Pronto")
        status_bar = ttk.Label(parent, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.grid(row=6, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))

    def validar_telefone(self, telefone: str) -> bool:
        """Valida o formato do telefone"""
        # Remove caracteres especiais
        telefone_limpo = re.sub(r'[^\d]', '', telefone)
        return len(telefone_limpo) >= 8 and len(telefone_limpo) <= 11

    def validar_nome(self, nome: str) -> bool:
        """Valida o nome do contato"""
        return len(nome.strip()) >= 2

    def formatar_telefone(self, telefone: str) -> str:
        """Formata o telefone para exibição"""
        telefone_limpo = re.sub(r'[^\d]', '', telefone)
        if len(telefone_limpo) == 11:
            return f"({telefone_limpo[:2]}) {telefone_limpo[2:7]}-{telefone_limpo[7:]}"
        elif len(telefone_limpo) == 10:
            return f"({telefone_limpo[:2]}) {telefone_limpo[2:6]}-{telefone_limpo[6:]}"
        else:
            return telefone

    def carregar_contatos(self):
        """Carrega contatos do arquivo CSV"""
        if os.path.exists(self.arquivo_csv):
            try:
                with open(self.arquivo_csv, 'r', newline='', encoding='utf-8') as csvfile:
                    reader = csv.DictReader(csvfile)
                    for row in reader:
                        if row['Nome'] and row['Telefone']:
                            self.contatos[row['Nome']] = row['Telefone']
                # Só atualiza o status se a barra de status já foi criada
                if hasattr(self, 'status_var'):
                    self.status_var.set(f"Carregados {len(self.contatos)} contatos")
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao carregar contatos: {str(e)}")

    def salvar_contatos(self):
        """Salva contatos no arquivo CSV"""
        try:
            print(f"Salvando {len(self.contatos)} contatos em: {self.arquivo_csv}")
            with open(self.arquivo_csv, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.writer(csvfile)
                writer.writerow(["Nome", "Telefone"])
                for nome, telefone in self.contatos.items():
                    writer.writerow([nome, telefone])
            print("Contatos salvos com sucesso!")
        except Exception as e:
            print(f"Erro ao salvar contatos: {str(e)}")
            messagebox.showerror("Erro", f"Erro ao salvar contatos: {str(e)}")

    def adicionar_contato(self):
        """Adiciona um novo contato"""
        nome = self.nome_entry.get().strip()
        telefone = self.telefone_entry.get().strip()
        
        if not self.validar_nome(nome):
            messagebox.showerror("Erro", "Nome deve ter pelo menos 2 caracteres.")
            return
            
        if not self.validar_telefone(telefone):
            messagebox.showerror("Erro", "Telefone deve ter entre 8 e 11 dígitos.")
            return
        
        if nome in self.contatos:
            messagebox.showerror("Erro", f"Contato '{nome}' já existe.")
            return
        
        self.contatos[nome] = telefone
        self.salvar_contatos()
        self.listar_contatos()
        self.limpar_campos()
        self.status_var.set(f"Contato '{nome}' adicionado com sucesso")

    def atualizar_contato(self):
        """Atualiza um contato existente"""
        nome = self.nome_entry.get().strip()
        telefone = self.telefone_entry.get().strip()
        
        if not self.validar_nome(nome):
            messagebox.showerror("Erro", "Nome deve ter pelo menos 2 caracteres.")
            return
            
        if not self.validar_telefone(telefone):
            messagebox.showerror("Erro", "Telefone deve ter entre 8 e 11 dígitos.")
            return
        
        if nome not in self.contatos:
            messagebox.showerror("Erro", f"Contato '{nome}' não encontrado.")
            return
        
        self.contatos[nome] = telefone
        self.salvar_contatos()
        self.listar_contatos()
        self.limpar_campos()
        self.status_var.set(f"Contato '{nome}' atualizado com sucesso")

    def remover_contato(self):
        """Remove um contato"""
        nome = self.nome_entry.get().strip()
        
        if not nome:
            messagebox.showerror("Erro", "Digite o nome do contato a ser removido.")
            return
        
        if nome not in self.contatos:
            messagebox.showerror("Erro", f"Contato '{nome}' não encontrado.")
            return
        
        if messagebox.askyesno("Confirmar", f"Deseja realmente remover o contato '{nome}'?"):
            del self.contatos[nome]
            self.salvar_contatos()
            self.listar_contatos()
            self.limpar_campos()
            self.status_var.set(f"Contato '{nome}' removido com sucesso")

    def buscar_contatos(self, event=None):
        """Busca contatos por nome ou telefone"""
        termo = self.busca_entry.get().strip().lower()
        
        # Limpar lista atual
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        if not termo:
            self.listar_contatos()
            return
        
        # Buscar contatos
        encontrados = []
        for nome, telefone in self.contatos.items():
            if termo in nome.lower() or termo in telefone:
                encontrados.append((nome, telefone))
        
        # Adicionar à lista
        for nome, telefone in encontrados:
            telefone_formatado = self.formatar_telefone(telefone)
            self.tree.insert('', tk.END, values=(nome, telefone_formatado))
        
        self.status_var.set(f"Encontrados {len(encontrados)} contatos")

    def selecionar_contato(self, event):
        """Seleciona um contato da lista"""
        selection = self.tree.selection()
        if selection:
            item = self.tree.item(selection[0])
            nome, telefone = item['values']
            
            # Remover formatação do telefone para edição
            telefone_limpo = re.sub(r'[^\d]', '', telefone)
            
            self.nome_entry.delete(0, tk.END)
            self.nome_entry.insert(0, nome)
            self.telefone_entry.delete(0, tk.END)
            self.telefone_entry.insert(0, telefone_limpo)

    def listar_contatos(self):
        """Lista todos os contatos"""
        # Limpar lista atual
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Adicionar contatos
        for nome, telefone in sorted(self.contatos.items()):
            telefone_formatado = self.formatar_telefone(telefone)
            self.tree.insert('', tk.END, values=(nome, telefone_formatado))
        
        self.status_var.set(f"Total de {len(self.contatos)} contatos")

    def limpar_campos(self):
        """Limpa os campos de entrada"""
        self.nome_entry.delete(0, tk.END)
        self.telefone_entry.delete(0, tk.END)
        self.busca_entry.delete(0, tk.END)
        self.nome_entry.focus()

    def exportar_contatos(self):
        """Exporta contatos para CSV"""
        if not self.contatos:
            messagebox.showwarning("Aviso", "Não há contatos para exportar.")
            return
        
        arquivo = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
            title="Salvar contatos como"
        )
        
        if arquivo:
            try:
                with open(arquivo, 'w', newline='', encoding='utf-8') as csvfile:
                    writer = csv.writer(csvfile)
                    writer.writerow(["Nome", "Telefone"])
                    for nome, telefone in self.contatos.items():
                        writer.writerow([nome, telefone])
                    messagebox.showinfo("Sucesso", f"Contatos exportados para '{arquivo}'")
                    self.status_var.set(f"Contatos exportados para {arquivo}")
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao exportar: {str(e)}")

    def importar_contatos(self):
        """Importa contatos de um arquivo CSV"""
        arquivo = filedialog.askopenfilename(
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
            title="Selecionar arquivo CSV para importar"
        )
        
        if arquivo:
            try:
                contatos_importados = 0
                with open(arquivo, 'r', newline='', encoding='utf-8') as csvfile:
                    reader = csv.DictReader(csvfile)
                    for row in reader:
                        if row['Nome'] and row['Telefone']:
                            nome = row['Nome'].strip()
                            telefone = row['Telefone'].strip()
                            if self.validar_nome(nome) and self.validar_telefone(telefone):
                                self.contatos[nome] = telefone
                                contatos_importados += 1
                
                self.salvar_contatos()
                self.listar_contatos()
                messagebox.showinfo("Sucesso", f"Importados {contatos_importados} contatos")
                self.status_var.set(f"Importados {contatos_importados} contatos")
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao importar: {str(e)}")

    def mostrar_sobre(self):
        """Mostra a janela 'Sobre' com informações da versão"""
        sobre_janela = tk.Toplevel(self.janela)
        sobre_janela.title("Sobre - Agenda Telefônica")
        sobre_janela.geometry("400x300")
        sobre_janela.resizable(False, False)
        sobre_janela.transient(self.janela)
        sobre_janela.grab_set()
        
        # Centralizar janela sobre
        sobre_janela.update_idletasks()
        x = (sobre_janela.winfo_screenwidth() // 2) - (400 // 2)
        y = (sobre_janela.winfo_screenheight() // 2) - (300 // 2)
        sobre_janela.geometry(f'400x300+{x}+{y}')
        
        # Frame principal
        main_frame = ttk.Frame(sobre_janela, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Título
        titulo = ttk.Label(main_frame, text="📞 Agenda Telefônica", 
                          font=('Arial', 18, 'bold'))
        titulo.pack(pady=(0, 10))
        
        # Versão
        versao = ttk.Label(main_frame, text=get_full_version_info(), 
                          font=('Arial', 12))
        versao.pack(pady=(0, 20))
        
        # Informações
        info_text = f"""
Desenvolvido em Python com Tkinter

Funcionalidades:
• Gerenciamento de contatos
• Busca inteligente
• Importação/Exportação CSV
• Interface moderna e responsiva
• Validação de dados
• Formatação automática de telefones

Tecnologias:
• Python 3.6+
• Tkinter (Interface gráfica)
• CSV (Armazenamento de dados)
• Regex (Validação e formatação)

Desenvolvido com ❤️ em Python
        """
        
        info = tk.Text(main_frame, height=12, width=45, wrap=tk.WORD, 
                      font=('Arial', 9), state=tk.DISABLED, bg='#f0f0f0')
        info.pack(pady=(0, 20))
        info.config(state=tk.NORMAL)
        info.insert(tk.END, info_text)
        info.config(state=tk.DISABLED)
        
        # Botão fechar
        ttk.Button(main_frame, text="Fechar", 
                  command=sobre_janela.destroy).pack()

    def run(self):
        """Executa a aplicação"""
        self.listar_contatos()
        # Atualiza o status com o número de contatos carregados
        if hasattr(self, 'status_var'):
            self.status_var.set(f"Pronto - {len(self.contatos)} contatos carregados")
        self.janela.mainloop()

if __name__ == "__main__":
    agenda = AgendaTelefonica()
    agenda.run()