import sympy as sp
import matplotlib.pyplot as plt
import os
import pdfkit

def limpar_latex(texto_latex):
    return texto_latex.replace(r'\limits', '')

def salvar_formula_imagem(latex_str, nome_arquivo):
    """Gera imagem PNG centralizada com proporção adequada"""
    fig = plt.figure(figsize=(8, 1.8)) 
    plt.text(0.5, 0.5, f"${limpar_latex(latex_str)}$", fontsize=20, ha='center', va='center')
    plt.axis('off')
    caminho = os.path.abspath(nome_arquivo).replace('\\', '/')
    plt.savefig(caminho, dpi=200, bbox_inches='tight', transparent=True)
    plt.close()
    return caminho

def gerar_relatorio_v12_realinhado():
    plt.rcParams.update({"mathtext.fontset": "stix", "font.family": "STIXGeneral"})
    print("\n--- ASSISTENTE DE CÁLCULO v12 (ALINHAMENTO ORIGINAL) ---")
    
    nome_input = input("Digite o nome da questão ou projeto: ").strip()
    nome_projeto = nome_input.replace(" ", "_") if nome_input else "Calculo_Final"
    nome_pdf = f"Relatorio_{nome_projeto}.pdf"

    try:
        opcao = int(input("Tipo (1-Simples, 2-Dupla, 3-Tripla): "))
        funcao_str = input("Digite a função f(x, y, z): ")
        f = sp.sympify(funcao_str)
        
        limites = []
        for v in ['x', 'y', 'z'][:opcao]:
            entrada = input(f"Limites de {v} (min,max): ").strip()
            v_min, v_max = entrada.split(',')
            limites.append((sp.Symbol(v), float(v_min), float(v_max)))

        # 1. Imagem Principal
        integral_total = sp.Integral(f, *limites)
        resultado_final = float(sp.integrate(f, *limites))
        res_fmt = "{:.2f}".format(resultado_final)
        img_principal = salvar_formula_imagem(f"{sp.latex(integral_total)} = {res_fmt}", "principal.png")

        # 2. Imagens dos Passos
        passos_imagens = []
        funcao_atual = f
        for i, (var, v_min, v_max) in enumerate(limites):
            res_parcial = sp.integrate(funcao_atual, (var, v_min, v_max))
            res_parcial_show = "{:.2f}".format(float(res_parcial)) if res_parcial.is_number else sp.latex(sp.simplify(res_parcial))
            
            passo_latex = f"\\int_{{{v_min}}}^{{{v_max}}} ({sp.latex(funcao_atual)}) \\, d{var} = {res_parcial_show}"
            nome_img = f"passo_{i}.png"
            passos_imagens.append(salvar_formula_imagem(passo_latex, nome_img))
            funcao_atual = res_parcial

        # 3. HTML com o segredo do alinhamento:
        # Usamos uma lista (ol) mas forçamos o texto ao centro.
        # O 'list-style-position: outside' mantém o número no começo da linha.
        itens_html = "".join([f"<li style='margin-bottom:40px; border-bottom: 1px solid #f0f0f0; padding-bottom:10px;'><div style='width:100%; text-align:center;'><img src='file:///{img}' style='max-width:90%;'></div></li>" for img in passos_imagens])
        
        html_content = f"""
        <!DOCTYPE html>
        <html lang="pt-br">
        <head><meta charset="UTF-8"></head>
        <body style="font-family: 'Segoe UI', sans-serif; padding: 40px; background-color: #f4f7f6;">
            <div style="max-width: 850px; margin: 0 auto; border: 2px solid #2c3e50; padding: 40px; border-radius: 15px; background: white; box-shadow: 0 4px 15px rgba(0,0,0,0.1);">
                <h1 style="text-align: center; color: #2c3e50; margin-bottom: 5px;">Memorial de Cálculo Profissional</h1>
                <p style="text-align: center; color: #7f8c8d; margin-top: 0;">Projeto: <b>{nome_input if nome_input else 'Cálculo Técnico'}</b></p>
                <hr style="margin: 20px 0; border: 0; border-top: 1px solid #eee;">
                
                <div style="text-align: center; margin: 40px 0;">
                    <img src="file:///{img_principal}" style="max-width: 100%;">
                </div>
                
                <h3 style="color: #2c3e50; border-left: 5px solid #3498db; padding-left: 15px; margin-bottom: 30px;">Passo a Passo da Resolução:</h3>
                
                <ol style="padding-left: 40px; margin: 0;">
                    {itens_html}
                </ol>
                
                <div style="background: #2c3e50; color: white; padding: 25px; border-radius: 8px; text-align: center; margin-top: 40px;">
                    <p style="margin:0; font-size: 1.5em;"><b>Resultado Final Consolidado: {res_fmt}</b></p>
                </div>
                <p style="text-align: center; font-size: 0.8em; color: #bdc3c7; margin-top: 30px;">SENAI São Caetano - Redes de Computadores</p>
            </div>
        </body>
        </html>
        """
        
        with open("temp.html", "w", encoding="utf-8") as file:
            file.write(html_content)

        options = {'enable-local-file-access': None, 'encoding': "UTF-8", 'quiet': ''}
        pdfkit.from_file("temp.html", nome_pdf, options=options)
        print(f"\n✨ Sucesso! '{nome_pdf}' gerado com alinhamento corrigido.")

    except Exception as e:
        print(f"\n❌ Erro: {e}")
    finally:
        for arq in ["temp.html", "principal.png"] + [f"passo_{i}.png" for i in range(4)]:
            if os.path.exists(arq): os.remove(arq)

if __name__ == "__main__":
    gerar_relatorio_v12_realinhado()