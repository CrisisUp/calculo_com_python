import sympy as sp
import matplotlib.pyplot as plt
import os
import pdfkit

def calcular_taylor_pdf():
    # Configuração visual premium
    plt.rcParams.update({"mathtext.fontset": "stix", "font.family": "STIXGeneral"})
    
    print("--- CALCULADORA DE POLINÔMIO DE TAYLOR (2 VARIÁVEIS) ---")
    
    try:
        # 1. Entradas do Usuário
        f_str = input("Digite a função f(x,y) (ex: x + y**2): ")
        ponto_x = float(input("Ponto x0: "))
        ponto_y = float(input("Ponto y0: "))
        ordem = int(input("Ordem do Polinômio (1 ou 2): "))

        x, y = sp.symbols('x y')
        f = sp.sympify(f_str)
        
        # 2. Cálculo do Polinômio de Taylor
        # Ordem 1: f(a,b) + fx(a,b)(x-a) + fy(a,b)(y-b)
        f_ponto = f.subs({x: ponto_x, y: ponto_y})
        fx = sp.diff(f, x).subs({x: ponto_x, y: ponto_y})
        fy = sp.diff(f, y).subs({x: ponto_x, y: ponto_y})
        
        polinomio = f_ponto + fx*(x - ponto_x) + fy*(y - ponto_y)

        if ordem == 2:
            # Adiciona termos de segunda ordem (Hessiana)
            fxx = sp.diff(f, x, 2).subs({x: ponto_x, y: ponto_y})
            fyy = sp.diff(f, y, 2).subs({x: ponto_x, y: ponto_y})
            fxy = sp.diff(f, x, y).subs({x: ponto_x, y: ponto_y})
            
            termo2 = (1/2) * (fxx*(x - ponto_x)**2 + 2*fxy*(x - ponto_x)*(y - ponto_y) + fyy*(y - ponto_y)**2)
            polinomio += termo2

        # 3. Gerar Imagem da Aproximação
        formula_latex = f"$P_{{{ordem}}}(x, y) = {sp.latex(sp.expand(polinomio))}$"
        
        fig = plt.figure(figsize=(10, 3))
        plt.text(0.5, 0.5, formula_latex, fontsize=20, ha='center', va='center')
        plt.axis('off')
        
        img_path = os.path.abspath("taylor_formula.png").replace('\\', '/')
        plt.savefig(img_path, dpi=300, bbox_inches='tight', transparent=True)
        plt.close()

        # 4. Gerar Relatório PDF
        html_content = f"""
        <!DOCTYPE html>
        <html lang="pt-br"><head><meta charset="UTF-8"></head>
        <body style="font-family: sans-serif; text-align: center; padding: 40px;">
            <div style="border: 2px solid #3498db; padding: 30px; border-radius: 15px; display: inline-block; background: white;">
                <h2 style="color: #2980b9;">Relatório de Aproximação de Taylor</h2>
                <p>Função original: <b>{f_str}</b> | Ponto: <b>({ponto_x}, {ponto_y})</b></p>
                <hr>
                <img src="file:///{img_path}" style="margin: 20px 0; max-width: 100%;">
                <p style="color: #7f8c8d;">Aproximação de Ordem {ordem} calculada com sucesso.</p>
            </div>
        </body></html>
        """
        
        with open("temp_taylor.html", "w", encoding="utf-8") as f_file:
            f_file.write(html_content)

        pdfkit.from_file("temp_taylor.html", "Resultado_Taylor.pdf", 
                         options={'enable-local-file-access': None, 'encoding': "UTF-8", 'quiet': ''})
        
        print("\n✅ Relatório 'Resultado_Taylor.pdf' gerado!")

    except Exception as e:
        print(f"\n❌ Erro: {e}")
    finally:
        if os.path.exists("temp_taylor.html"): os.remove("temp_taylor.html")
        if os.path.exists("taylor_formula.png"): os.remove("taylor_formula.png")

if __name__ == "__main__":
    calcular_taylor_pdf()