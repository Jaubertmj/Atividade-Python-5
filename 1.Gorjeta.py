#Calculadora de Gorjeta
print("Calcule aqui a gorjeta")
import tkinter as tk
from tkinter import messagebox
from tkinter import font

class CalculadorGorjeta:
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("Calculador de Gorjeta")
        self.janela.geometry("550x700")
        self.janela.configure(bg="#f0f0f0")
        
        fonte_titulo = font.Font(family="Arial", size=16, weight="bold")
        fonte_label = font.Font(family="Arial", size=11)
        fonte_botao = font.Font(family="Arial", size=11, weight="bold")
        
        # Título
        titulo = tk.Label(self.janela, text="Calculador de Gorjeta", font=fonte_titulo, bg="#f0f0f0", fg="#FF6F00")
        titulo.pack(pady=20)
        
        # Frame entrada
        frame_entrada = tk.Frame(self.janela, bg="#ffffff", relief="solid", borderwidth=1)
        frame_entrada.pack(pady=10, padx=20, fill="x")
        
        tk.Label(frame_entrada, text="Valor Total da Conta (R$):", font=fonte_label, bg="#ffffff").pack(anchor="w", pady=(10, 5), padx=15)
        self.entrada_conta = tk.Entry(frame_entrada, font=fonte_label, width=25, relief="solid", borderwidth=1)
        self.entrada_conta.pack(anchor="w", padx=15, pady=(0, 15))
        
        tk.Label(frame_entrada, text="Porcentagem de Gorjeta (%):", font=fonte_label, bg="#ffffff").pack(anchor="w", pady=(0, 5), padx=15)
        
        frame_porc = tk.Frame(frame_entrada, bg="#ffffff")
        frame_porc.pack(anchor="w", padx=15, pady=(0, 15))
        
        self.entrada_porcentagem = tk.Entry(frame_porc, font=fonte_label, width=10, relief="solid", borderwidth=1)
        self.entrada_porcentagem.pack(side="left", padx=(0, 15))
        self.entrada_porcentagem.insert(0, "15")
        
        # Botões de atalho
        tk.Button(frame_porc, text="10%", font=fonte_label, bg="#E8F5E9", command=lambda: self.entrada_porcentagem.delete(0, tk.END) or self.entrada_porcentagem.insert(0, "10")).pack(side="left", padx=2)
        tk.Button(frame_porc, text="15%", font=fonte_label, bg="#E8F5E9", command=lambda: self.entrada_porcentagem.delete(0, tk.END) or self.entrada_porcentagem.insert(0, "15")).pack(side="left", padx=2)
        tk.Button(frame_porc, text="20%", font=fonte_label, bg="#E8F5E9", command=lambda: self.entrada_porcentagem.delete(0, tk.END) or self.entrada_porcentagem.insert(0, "20")).pack(side="left", padx=2)
        tk.Button(frame_porc, text="25%", font=fonte_label, bg="#E8F5E9", command=lambda: self.entrada_porcentagem.delete(0, tk.END) or self.entrada_porcentagem.insert(0, "25")).pack(side="left", padx=2)
        
        # Frame botões
        frame_botoes = tk.Frame(self.janela, bg="#f0f0f0")
        frame_botoes.pack(pady=15, padx=20, fill="x")
        
        btn_calcular = tk.Button(frame_botoes, text="Calcular Gorjeta", font=fonte_botao, bg="#FF6F00", fg="white", padx=15, pady=10, command=self.calcular_gorjeta)
        btn_calcular.pack(side="left", padx=5, fill="x", expand=True)
        
        btn_limpar = tk.Button(frame_botoes, text="Limpar", font=fonte_botao, bg="#E53935", fg="white", padx=15, pady=10, command=self.limpar)
        btn_limpar.pack(side="left", padx=5, fill="x", expand=True)
        
        # Frame resultado
        frame_resultado = tk.Frame(self.janela, bg="#f0f0f0")
        frame_resultado.pack(pady=10, padx=20, fill="both", expand=True)
        
        tk.Label(frame_resultado, text="Resultado", font=font.Font(family="Arial", size=11, weight="bold"), bg="#f0f0f0", fg="#FF6F00").pack(anchor="w", pady=(0, 10))
        
        frame_info = tk.Frame(frame_resultado, bg="#ffffff", relief="solid", borderwidth=1)
        frame_info.pack(fill="both", expand=True)
        
        self.resultado_text = tk.Text(frame_info, font=font.Font(family="Courier", size=11), height=12, width=55, relief="flat", state="disabled", bg="#f9f9f9", padx=15, pady=15)
        self.resultado_text.pack(pady=10, padx=10, fill="both", expand=True)
    
    def calcular_gorjeta_func(self, valor_conta, porcentagem_gorjeta):
        """Calcula a gorjeta baseada na conta e porcentagem"""
        return (valor_conta * porcentagem_gorjeta) / 100
    
    def calcular_gorjeta(self):
        try:
            valor_conta_str = self.entrada_conta.get().strip()
            porcentagem_str = self.entrada_porcentagem.get().strip()
            
            if not valor_conta_str or not porcentagem_str:
                messagebox.showerror("Erro", "Preencha todos os campos!")
                return
            
            valor_conta = float(valor_conta_str)
            porcentagem = float(porcentagem_str)
            
            if valor_conta <= 0 or porcentagem < 0:
                messagebox.showerror("Erro", "Insira valores positivos!")
                return
            
            # Calcular gorjeta usando a função
            gorjeta = self.calcular_gorjeta_func(valor_conta, porcentagem)
            total_com_gorjeta = valor_conta + gorjeta
            
            self.resultado_text.config(state="normal")
            self.resultado_text.delete(1.0, tk.END)
            
            resultado = f"""
CÁLCULO DE GORJETA:
{'='*50}
Valor da Conta: R$ {valor_conta:>10.2f}
Porcentagem: {porcentagem:>10.1f}%

{'='*50}
RESULTADO:
{'='*50}
Valor da Gorjeta: R$ {gorjeta:>10.2f}
Valor Total: R$ {total_com_gorjeta:>10.2f}

{'='*50}
INFORMAÇÕES ADICIONAIS:
{'='*50}
Por Pessoa (4 pessoas):
  Conta: R$ {valor_conta/4:>8.2f}
  Gorjeta: R$ {gorjeta/4:>8.2f}
  Total: R$ {total_com_gorjeta/4:>8.2f}
"""
            self.resultado_text.insert(tk.END, resultado)
            self.resultado_text.config(state="disabled")
        
        except ValueError:
            messagebox.showerror("Erro", "Insira valores numéricos válidos!")
    
    def limpar(self):
        self.entrada_conta.delete(0, tk.END)
        self.entrada_porcentagem.delete(0, tk.END)
        self.entrada_porcentagem.insert(0, "15")
        self.resultado_text.config(state="normal")
        self.resultado_text.delete(1.0, tk.END)
        self.resultado_text.config(state="disabled")
        self.entrada_conta.focus()

if __name__ == "__main__":
    janela = tk.Tk()
    app = CalculadorGorjeta(janela)
    janela.mainloop()