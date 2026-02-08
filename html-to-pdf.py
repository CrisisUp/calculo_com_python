import pdfkit
import os

def converter_para_pdf(arquivo_html, arquivo_pdf):
    # Configurações para garantir que o PDF suporte o MathJax e fontes externas
    opcoes = {
        'enable-local-file-access': None,
        'encoding': "UTF-8",
        'quiet': ''
    }
    
    try:
        pdfkit.from_file(arquivo_html, arquivo_pdf, options=opcoes)
        print(f"PDF gerado com sucesso: {os.path.abspath(arquivo_pdf)}")
    except Exception as e:
        print(f"Erro ao gerar PDF: {e}")

if __name__ == "__main__":
    # Primeiro geramos o HTML (usando a função do passo anterior)
    # gerar_relatorio_premium() 
    
    # Depois convertemos para PDF
    converter_para_pdf("relatorio_premium.html", "Relatorio_Engenharia.pdf")