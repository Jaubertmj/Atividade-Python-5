#verificando preço com desconto
print("bem vindo, verifique o preço com desconto")
import tkinter as tk
from tkinter import messagebox
from tkinter import font

class CalculadorDesconto:
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("Calculador de Desconto")
        self.janela.geometry("550x750")
        self.janela.configure(bg="#f0f0f0")
        
        fonte_titulo = font.Font(family="Arial", size=16, weight="bold")
        fonte_label = font.Font(family="Arial", size=11)
        fonte_botao = font.Font(family="Arial", size=11, weight="bold")
        
        # Título
        titulo = tk.Label(self.janela, text="Calculador de Desconto", font=fonte_titulo, bg="#f0f0f0", fg="#00897B")
        titulo.pack(pady=20)
        
        # Frame entrada
        frame_entrada = tk.Frame(self.janela, bg="#ffffff", relief="solid", borderwidth=1)
        frame_entrada.pack(pady=10, padx=20, fill="x")
        
        tk.Label(frame_entrada, text="Preço Original (R$):", font=fonte_label, bg="#ffffff").pack(anchor="w", pady=(10, 5), padx=15)
        self.entrada_preco = tk.Entry(frame_entrada, font=fonte_label, width=25, relief="solid", borderwidth=1)
        self.entrada_preco.pack(anchor="w", padx=15, pady=(0, 15))
        
        tk.Label(frame_entrada, text="Desconto (%):", font=fonte_label, bg="#ffffff").pack(anchor="w", pady=(0, 5), padx=15)
        
        frame_desc = tk.Frame(frame_entrada, bg="#ffffff")
        frame_desc.pack(anchor="w", padx=15, pady=(0, 15))
        
        self.entrada_desconto = tk.Entry(frame_desc, font=fonte_label, width=10, relief="solid", borderwidth=1)
        self.entrada_desconto.pack(side="left", padx=(0, 15))
        self.entrada_desconto.insert(0, "10")
        
        # Botões de atalho
        tk.Button(frame_desc, text="5%", font=fonte_label, bg="#E0F2F1", command=lambda: self.entrada_desconto.delete(0, tk.END) or self.entrada_desconto.insert(0, "5")).pack(side="left", padx=2)
        tk.Button(frame_desc, text="10%", font=fonte_label, bg="#E0F2F1", command=lambda: self.entrada_desconto.delete(0, tk.END) or self.entrada_desconto.insert(0, "10")).pack(side="left", padx=2)
        tk.Button(frame_desc, text="20%", font=fonte_label, bg="#E0F2F1", command=lambda: self.entrada_desconto.delete(0, tk.END) or self.entrada_desconto.insert(0, "20")).pack(side="left", padx=2)
        tk.Button(frame_desc, text="50%", font=fonte_label, bg="#E0F2F1", command=lambda: self.entrada_desconto.delete(0, tk.END) or self.entrada_desconto.insert(0, "50")).pack(side="left", padx=2)
        
        # Frame botões
        frame_botoes = tk.Frame(self.janela, bg="#f0f0f0")
        frame_botoes.pack(pady=15, padx=20, fill="x")
        
        btn_calcular = tk.Button(frame_botoes, text="Calcular Desconto", font=fonte_botao, bg="#00897B", fg="white", padx=15, pady=10, command=self.calcular_desconto)
        btn_calcular.pack(side="left", padx=5, fill="x", expand=True)
        
        btn_limpar = tk.Button(frame_botoes, text="Limpar", font=fonte_botao, bg="#E53935", fg="white", padx=15, pady=10, command=self.limpar)
        btn_limpar.pack(side="left", padx=5, fill="x", expand=True)
        
        # Frame resultado
        frame_resultado = tk.Frame(self.janela, bg="#f0f0f0")
        frame_resultado.pack(pady=10, padx=20, fill="both", expand=True)
        
        tk.Label(frame_resultado, text="Resultado", font=font.Font(family="Arial", size=11, weight="bold"), bg="#f0f0f0", fg="#00897B").pack(anchor="w", pady=(0, 10))
        
        frame_info = tk.Frame(frame_resultado, bg="#ffffff", relief="solid", borderwidth=1)
        frame_info.pack(fill="both", expand=True)
        
        self.resultado_text = tk.Text(frame_info, font=font.Font(family="Courier", size=11), height=12, width=55, relief="flat", state="disabled", bg="#f9f9f9", padx=15, pady=15)
        self.resultado_text.pack(pady=10, padx=10, fill="both", expand=True)
    
    def calcular_desconto_valor(self, preco, desconto_percentual):
        """Calcula o valor do desconto"""
        return (preco * desconto_percentual) / 100
    
    def calcular_preco_final(self, preco, desconto_valor):
        """Calcula o preço final após desconto"""
        return preco - desconto_valor
    
    def calcular_desconto(self):
        try:
            preco_str = self.entrada_preco.get().strip()
            desconto_str = self.entrada_desconto.get().strip()
            
            if not preco_str or not desconto_str:
                messagebox.showerror("Erro", "Preencha todos os campos!")
                return
            
            preco = float(preco_str)
            desconto_percentual = float(desconto_str)
            
            if preco <= 0 or desconto_percentual < 0 or desconto_percentual > 100:
                messagebox.showerror("Erro", "Insira valores positivos válidos!")
                return
            
            # Calcular desconto e preço final
            valor_desconto = self.calcular_desconto_valor(preco, desconto_percentual)
            preco_final = self.calcular_preco_final(preco, valor_desconto)
            
            # Arredondar para 2 casas decimais
            valor_desconto = round(valor_desconto, 2)
            preco_final = round(preco_final, 2)
            
            self.resultado_text.config(state="normal")
            self.resultado_text.delete(1.0, tk.END)
            
            resultado = f"""
CÁLCULO DE DESCONTO:
{'='*50}
Preço Original: R$ {preco:>10.2f}
Desconto: {desconto_percentual:>10.1f}%

{'='*50}
RESULTADO FINAL:
{'='*50}
Valor do Desconto: R$ {valor_desconto:>10.2f}
Preço com Desconto: R$ {preco_final:>10.2f}

{'='*50}
ECONOMIA:
{'='*50}
Você economizou: R$ {valor_desconto:>10.2f}
Percentual salvo: {desconto_percentual:>10.1f}%

{'='*50}
RESUMO COMPARATIVO:
{'='*50}
Preço Sem Desconto: R$ {preco:>10.2f}
Preço Com Desconto: R$ {preco_final:>10.2f}
Diferença: R$ {valor_desconto:>10.2f}

Economia Total: {((valor_desconto/preco)*100):.2f}%
"""
            self.resultado_text.insert(tk.END, resultado)
            self.resultado_text.config(state="disabled")
        
        except ValueError:
            messagebox.showerror("Erro", "Insira valores numéricos válidos!")
    
    def limpar(self):
        self.entrada_preco.delete(0, tk.END)
        self.entrada_desconto.delete(0, tk.END)
        self.entrada_desconto.insert(0, "10")
        self.resultado_text.config(state="normal")
        self.resultado_text.delete(1.0, tk.END)
        self.resultado_text.config(state="disabled")
        self.entrada_preco.focus()

if __name__ == "__main__":
    janela = tk.Tk()
    app = CalculadorDesconto(janela)
    janela.mainloop()