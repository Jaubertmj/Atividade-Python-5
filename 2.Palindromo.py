#Verificando palindromo
print("BEM VINDO AO VERIFICADOR DE PALINDROMO")
import tkinter as tk
from tkinter import messagebox
from tkinter import font

class VerificadorPalindromo:
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("Verificador de Palíndromo")
        self.janela.geometry("550x700")
        self.janela.configure(bg="#f0f0f0")
        
        fonte_titulo = font.Font(family="Arial", size=16, weight="bold")
        fonte_label = font.Font(family="Arial", size=11)
        fonte_botao = font.Font(family="Arial", size=11, weight="bold")
        
        # Título
        titulo = tk.Label(self.janela, text="Verificador de Palíndromo", font=fonte_titulo, bg="#f0f0f0", fg="#1565C0")
        titulo.pack(pady=20)
        
        # Frame entrada
        frame_entrada = tk.Frame(self.janela, bg="#ffffff", relief="solid", borderwidth=1)
        frame_entrada.pack(pady=10, padx=20, fill="x")
        
        tk.Label(frame_entrada, text="Digite uma Palavra ou Frase:", font=fonte_label, bg="#ffffff").pack(anchor="w", pady=(10, 5), padx=15)
        
        self.entrada_texto = tk.Entry(frame_entrada, font=fonte_label, width=30, relief="solid", borderwidth=1)
        self.entrada_texto.pack(anchor="w", padx=15, pady=(0, 15))
        self.entrada_texto.bind("<Return>", lambda e: self.verificar_palindromo())
        
        tk.Label(frame_entrada, text="(Espaços e pontuação são ignorados)", font=font.Font(family="Arial", size=9), bg="#ffffff", fg="#666").pack(anchor="w", padx=15, pady=(0, 10))
        
        # Frame botões
        frame_botoes = tk.Frame(self.janela, bg="#f0f0f0")
        frame_botoes.pack(pady=15, padx=20, fill="x")
        
        btn_verificar = tk.Button(frame_botoes, text="Verificar", font=fonte_botao, bg="#1565C0", fg="white", padx=15, pady=10, command=self.verificar_palindromo)
        btn_verificar.pack(side="left", padx=5, fill="x", expand=True)
        
        btn_limpar = tk.Button(frame_botoes, text="Limpar", font=fonte_botao, bg="#E53935", fg="white", padx=15, pady=10, command=self.limpar)
        btn_limpar.pack(side="left", padx=5, fill="x", expand=True)
        
        # Frame resultado
        frame_resultado = tk.Frame(self.janela, bg="#f0f0f0")
        frame_resultado.pack(pady=10, padx=20, fill="both", expand=True)
        
        tk.Label(frame_resultado, text="Resultado", font=font.Font(family="Arial", size=11, weight="bold"), bg="#f0f0f0", fg="#1565C0").pack(anchor="w", pady=(0, 10))
        
        frame_info = tk.Frame(frame_resultado, bg="#ffffff", relief="solid", borderwidth=1)
        frame_info.pack(fill="both", expand=True)
        
        self.resultado_text = tk.Text(frame_info, font=font.Font(family="Courier", size=10), height=12, width=55, relief="flat", state="disabled", bg="#f9f9f9", padx=15, pady=15, wrap="word")
        self.resultado_text.pack(pady=10, padx=10, fill="both", expand=True)
    
    def eh_palindromo(self, texto):
        """Verifica se o texto é um palíndromo"""
        # Remove espaços, pontuação e converte para minúsculas
        caracteres_validos = ""
        for char in texto:
            if char.isalnum():
                caracteres_validos += char.lower()
        
        # Verifica se é igual ao reverso
        return caracteres_validos == caracteres_validos[::-1]
    
    def verificar_palindromo(self):
        texto_entrada = self.entrada_texto.get().strip()
        
        if not texto_entrada:
            messagebox.showerror("Erro", "Digite uma palavra ou frase!")
            return
        
        # Verificar usando a função
        resultado = self.eh_palindromo(texto_entrada)
        resposta = "Sim ✅" if resultado else "Não ❌"
        emoji = "✅" if resultado else "❌"
        cor = "#4CAF50" if resultado else "#F44336"
        
        # Mostrar versão processada
        processado = ''.join(c.lower() for c in texto_entrada if c.isalnum())
        reverso = processado[::-1]
        
        # Encontrar alguns exemplos de palíndromos
        exemplos_palindromos = ["ama", "asa", "arara", "radar", "reviver", "osso", "solos"]
        
        self.resultado_text.config(state="normal")
        self.resultado_text.delete(1.0, tk.END)
        
        resultado_texto = f"""
ANÁLISE DE PALÍNDROMO:
{'='*50}
Texto Original: {texto_entrada}

{'='*50}
RESULTADO: {emoji} {resposta}

{'='*50}
PROCESSAMENTO:
Texto Processado: {processado}
Texto Reverso: {reverso}

Coincide? {'SIM' if resultado else 'NÃO'}

{'='*50}
EXPLICAÇÃO:
Um palíndromo é uma palavra ou frase que
se lê igual de trás para frente, ignorando
espaços e pontuação.

EXEMPLOS DE PALÍNDROMOS:
{'='*50}
"""
        for exemplo in exemplos_palindromos:
            resultado_texto += f"  • {exemplo}\n"
        
        resultado_texto += f"""
{'='*50}
INFORMAÇÕES:
Comprimento: {len(processado)} caracteres
É Palíndromo? {'SIM ✅' if resultado else 'NÃO ❌'}
"""
        
        self.resultado_text.insert(tk.END, resultado_texto)
        self.resultado_text.config(state="disabled")
    
    def limpar(self):
        self.entrada_texto.delete(0, tk.END)
        self.resultado_text.config(state="normal")
        self.resultado_text.delete(1.0, tk.END)
        self.resultado_text.config(state="disabled")
        self.entrada_texto.focus()

if __name__ == "__main__":
    janela = tk.Tk()
    app = VerificadorPalindromo(janela)
    janela.mainloop()