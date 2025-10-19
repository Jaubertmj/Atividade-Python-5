#Quantos dias de vida
print("Calculadora de dias da vida")
import tkinter as tk
from tkinter import messagebox
from tkinter import font
from datetime import datetime, date

class CalculadorDiasVividos:
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("Calculador de Dias Vividos")
        self.janela.geometry("600x850")
        self.janela.configure(bg="#f0f0f0")
        
        fonte_titulo = font.Font(family="Arial", size=16, weight="bold")
        fonte_label = font.Font(family="Arial", size=11)
        fonte_botao = font.Font(family="Arial", size=11, weight="bold")
        
        # Título
        titulo = tk.Label(self.janela, text="Calculador de Dias Vividos", font=fonte_titulo, bg="#f0f0f0", fg="#6A1B9A")
        titulo.pack(pady=20)
        
        # Frame entrada
        frame_entrada = tk.Frame(self.janela, bg="#ffffff", relief="solid", borderwidth=1)
        frame_entrada.pack(pady=10, padx=20, fill="x")
        
        tk.Label(frame_entrada, text="Data de Nascimento:", font=font.Font(family="Arial", size=11, weight="bold"), bg="#ffffff").pack(anchor="w", pady=(10, 10), padx=15)
        
        # Frame para data
        frame_data = tk.Frame(frame_entrada, bg="#ffffff")
        frame_data.pack(anchor="w", padx=15, pady=(0, 15), fill="x")
        
        tk.Label(frame_data, text="Dia:", font=fonte_label, bg="#ffffff").pack(side="left", padx=(0, 5))
        self.entrada_dia = tk.Entry(frame_data, font=fonte_label, width=5, relief="solid", borderwidth=1, justify="center")
        self.entrada_dia.pack(side="left", padx=(0, 15))
        self.entrada_dia.insert(0, "01")
        
        tk.Label(frame_data, text="Mês:", font=fonte_label, bg="#ffffff").pack(side="left", padx=(0, 5))
        self.entrada_mes = tk.Entry(frame_data, font=fonte_label, width=5, relief="solid", borderwidth=1, justify="center")
        self.entrada_mes.pack(side="left", padx=(0, 15))
        self.entrada_mes.insert(0, "01")
        
        tk.Label(frame_data, text="Ano:", font=fonte_label, bg="#ffffff").pack(side="left", padx=(0, 5))
        self.entrada_ano = tk.Entry(frame_data, font=fonte_label, width=8, relief="solid", borderwidth=1, justify="center")
        self.entrada_ano.pack(side="left")
        self.entrada_ano.insert(0, "2000")
        
        tk.Label(frame_entrada, text="(DD/MM/YYYY)", font=font.Font(family="Arial", size=9), bg="#ffffff", fg="#666").pack(anchor="w", padx=15, pady=(0, 15))
        
        # Frame botões
        frame_botoes = tk.Frame(self.janela, bg="#f0f0f0")
        frame_botoes.pack(pady=15, padx=20, fill="x")
        
        btn_calcular = tk.Button(frame_botoes, text="Calcular", font=fonte_botao, bg="#6A1B9A", fg="white", padx=15, pady=10, command=self.calcular_dias)
        btn_calcular.pack(side="left", padx=5, fill="x", expand=True)
        
        btn_hoje = tk.Button(frame_botoes, text="Hoje", font=fonte_botao, bg="#512DA8", fg="white", padx=15, pady=10, command=self.data_hoje)
        btn_hoje.pack(side="left", padx=5, fill="x", expand=True)
        
        btn_limpar = tk.Button(frame_botoes, text="Limpar", font=fonte_botao, bg="#E53935", fg="white", padx=15, pady=10, command=self.limpar)
        btn_limpar.pack(side="left", padx=5, fill="x", expand=True)
        
        # Frame resultado
        frame_resultado = tk.Frame(self.janela, bg="#f0f0f0")
        frame_resultado.pack(pady=10, padx=20, fill="both", expand=True)
        
        tk.Label(frame_resultado, text="Resultado da Análise", font=font.Font(family="Arial", size=11, weight="bold"), bg="#f0f0f0", fg="#6A1B9A").pack(anchor="w", pady=(0, 10))
        
        frame_info = tk.Frame(frame_resultado, bg="#ffffff", relief="solid", borderwidth=1)
        frame_info.pack(fill="both", expand=True)
        
        scrollbar = tk.Scrollbar(frame_info)
        scrollbar.pack(side="right", fill="y")
        
        self.resultado_text = tk.Text(frame_info, font=font.Font(family="Courier", size=10), height=14, width=60, relief="flat", state="disabled", bg="#f9f9f9", padx=15, pady=15, wrap="word", yscrollcommand=scrollbar.set)
        self.resultado_text.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=self.resultado_text.yview)
    
    def calcular_dias(self):
        try:
            dia = int(self.entrada_dia.get())
            mes = int(self.entrada_mes.get())
            ano = int(self.entrada_ano.get())
            
            # Validar data
            if mes < 1 or mes > 12:
                messagebox.showerror("Erro", "Mês deve estar entre 1 e 12!")
                return
            
            if dia < 1 or dia > 31:
                messagebox.showerror("Erro", "Dia deve estar entre 1 e 31!")
                return
            
            if ano < 1900 or ano > datetime.now().year:
                messagebox.showerror("Erro", f"Ano deve estar entre 1900 e {datetime.now().year}!")
                return
            
            # Criar data de nascimento
            data_nascimento = date(ano, mes, dia)
            
            # Validar se não é data futura
            if data_nascimento > date.today():
                messagebox.showerror("Erro", "A data de nascimento não pode ser no futuro!")
                return
            
            # Calcular dias vividos
            data_hoje = date.today()
            dias_vividos = (data_hoje - data_nascimento).days
            
            # Calcular idade em anos e meses
            idade_anos = data_hoje.year - data_nascimento.year
            idade_meses = data_hoje.month - data_nascimento.month
            
            if data_hoje.day < data_nascimento.day:
                idade_meses -= 1
            
            if idade_meses < 0:
                idade_anos -= 1
                idade_meses += 12
            
            # Calcular semanas e dias restantes
            semanas = dias_vividos // 7
            dias_restantes = dias_vividos % 7
            
            # Calcular horas, minutos e segundos (estimado)
            horas_vividas = dias_vividos * 24
            minutos_vividos = horas_vividas * 60
            segundos_vividos = minutos_vividos * 60
            
            # Próximo aniversário
            proximo_aniversario = date(data_hoje.year, data_nascimento.month, data_nascimento.day)
            if proximo_aniversario < data_hoje:
                proximo_aniversario = date(data_hoje.year + 1, data_nascimento.month, data_nascimento.day)
            
            dias_para_aniversario = (proximo_aniversario - data_hoje).days
            
            self.resultado_text.config(state="normal")
            self.resultado_text.delete(1.0, tk.END)
            
            resultado = f"""
ANÁLISE DE DIAS VIVIDOS:
{'='*55}
Data de Nascimento: {data_nascimento.strftime('%d/%m/%Y')}
Data Atual: {data_hoje.strftime('%d/%m/%Y')}

IDADE ATUAL:
{'='*55}
Anos: {idade_anos}
Meses: {idade_meses}
Idade Completa: {idade_anos} anos e {idade_meses} meses

TEMPO VIVIDO:
{'='*55}
Dias Vividos: {dias_vividos:,} dias
Semanas: {semanas:,} semanas
Dias Restantes: {dias_restantes} dias

CONVERSÕES:
{'='*55}
Horas: {horas_vividas:,} horas
Minutos: {minutos_vividos:,} minutos
Segundos: {segundos_vividos:,} segundos

PRÓXIMO ANIVERSÁRIO:
{'='*55}
Data: {proximo_aniversario.strftime('%d/%m/%Y')}
Dias Faltando: {dias_para_aniversario} dias

INFORMAÇÕES EXTRAS:
{'='*55}
Mês de Nascimento: {self.get_mes_nome(data_nascimento.month)}
Dia da Semana (Nascimento): {self.get_dia_semana(data_nascimento)}
Dia da Semana (Hoje): {self.get_dia_semana(data_hoje)}
"""
            self.resultado_text.insert(tk.END, resultado)
            self.resultado_text.config(state="disabled")
        
        except ValueError:
            messagebox.showerror("Erro", "Insira valores numéricos válidos!")
        except Exception as e:
            messagebox.showerror("Erro", f"Data inválida! {str(e)}")
    
    def get_mes_nome(self, mes):
        meses = ["Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho",
                 "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"]
        return meses[mes - 1]
    
    def get_dia_semana(self, data):
        dias = ["Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo"]
        return dias[data.weekday()]
    
    def data_hoje(self):
        hoje = date.today()
        self.entrada_dia.delete(0, tk.END)
        self.entrada_dia.insert(0, str(hoje.day))
        self.entrada_mes.delete(0, tk.END)
        self.entrada_mes.insert(0, str(hoje.month))
        self.entrada_ano.delete(0, tk.END)
        self.entrada_ano.insert(0, str(hoje.year))
    
    def limpar(self):
        self.entrada_dia.delete(0, tk.END)
        self.entrada_dia.insert(0, "01")
        self.entrada_mes.delete(0, tk.END)
        self.entrada_mes.insert(0, "01")
        self.entrada_ano.delete(0, tk.END)
        self.entrada_ano.insert(0, "2000")
        self.resultado_text.config(state="normal")
        self.resultado_text.delete(1.0, tk.END)
        self.resultado_text.config(state="disabled")
        self.entrada_dia.focus()

if __name__ == "__main__":
    janela = tk.Tk()
    app = CalculadorDiasVividos(janela)
    janela.mainloop()