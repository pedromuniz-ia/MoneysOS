import os
from PIL import Image, ImageDraw, ImageFont

def criar_arte_agro_limpa():
    modelo_path = "saidas/GMB-fotos-prontas/empresa-energia-solar-goiania-opcao-1.jpg"
    # Usamos a foto rural limpa que geramos com IA
    agro_original_path = "saidas/originais-chatgpt/ChatGPT Image Jun 1, 2026, 03_00_47 PM.png" # Usamos qualquer referencia, mas vamos pegar a limpa convertida
    # A foto rural limpa salva anteriormente
    agro_limpa_path = "saidas/GMB-fotos-prontas/energia-solar-agro-rural.jpg"
    saida_path = "saidas/GMB-fotos-prontas/energia-solar-agro-rural-v2.jpg"
    
    if not os.path.exists(modelo_path):
        print(f"Erro: Modelo não encontrado em {modelo_path}")
        return
    if not os.path.exists(agro_limpa_path):
        # Se nao existir a limpa, tenta gerar a partir do PNG convertido
        print(f"Erro: Imagem do Agro limpa não encontrada em {agro_limpa_path}")
        return
        
    print("Iniciando montagem da arte limpa do Agro...")
    
    # 1. Carrega as imagens
    img_modelo = Image.open(modelo_path).convert("RGBA")
    img_agro = Image.open(agro_limpa_path).convert("RGBA")
    
    width, height = img_modelo.size # 1254 x 1254
    
    # 2. Redimensiona a foto do Agro para o tamanho total
    img_agro_redim = img_agro.resize((width, height), Image.Resampling.LANCZOS)
    
    # 3. Cria a imagem final com a foto do Agro de fundo
    img_final = img_agro_redim.copy()
    
    # 4. Cola o cabeçalho original (Y=0 a Y=350) com degradê para fusão
    cabecalho = img_modelo.crop((0, 0, width, 350))
    mascara_cabecalho = Image.new("L", (width, 350), 255)
    draw_mask_c = ImageDraw.Draw(mascara_cabecalho)
    # Degradê de Y=220 a Y=350 para sumir suavemente na foto do Agro
    for y in range(220, 350):
        alpha = int(255 * (1.0 - (y - 220) / (350 - 220)))
        draw_mask_c.line((0, y, width, y), fill=alpha)
    img_final.paste(cabecalho, (0, 0), mascara_cabecalho)
    
    # 5. Desenha um degradê azul escuro no rodapé (Y=750 a Y=1254)
    # Isso evita que o fundo da foto do Agro brigue com o texto e cria o mesmo clima escuro do modelo
    draw = ImageDraw.Draw(img_final)
    
    # Degradê de Y=750 a Y=950 (do transparente para o azul escuro sólido)
    cor_azul = (14, 39, 80, 255)
    for y in range(750, 950):
        # Fator de interpolação
        fator = (y - 750) / (950 - 750)
        # Cria uma camada semi-transparente
        overlay = Image.new("RGBA", (width, 1), (14, 39, 80, int(255 * fator)))
        img_final.paste(overlay, (0, y), overlay)
        
    # Preenche o rodapé sólido abaixo de Y=950
    draw.rectangle([0, 950, width, height], fill=cor_azul)
    
    # 6. Desenha a caixa de texto laranja
    # Coordenadas originais da caixa: [220, 1004, 960, 1169]
    cor_laranja = (244, 115, 11, 255)
    draw.rectangle([220, 1004, 960, 1169], fill=cor_laranja)
    
    # 7. Carrega as fontes do Windows
    font_path_black = "C:\\Windows\\Fonts\\ariblk.ttf" # Arial Black
    font_path_bold = "C:\\Windows\\Fonts\\arialbd.ttf" # Arial Bold
    
    font_grande = None
    font_caixa = None
    
    if os.path.exists(font_path_black):
        font_grande = ImageFont.truetype(font_path_black, 150) # "Energia" e "Solar"
        font_caixa = ImageFont.truetype(font_path_black, 105)  # "Agro Rural"
    elif os.path.exists(font_path_bold):
        font_grande = ImageFont.truetype(font_path_bold, 150)
        font_caixa = ImageFont.truetype(font_path_bold, 105)
    else:
        font_grande = ImageFont.load_default()
        font_caixa = ImageFont.load_default()
        print("Aviso: Usando fonte padrão.")
        
    # 8. Desenha os textos
    
    # Função para desenhar texto centralizado
    def desenhar_texto_centralizado(texto, y_pos, font, fill_color):
        try:
            bbox = draw.textbbox((0, 0), texto, font=font)
            w = bbox[2] - bbox[0]
        except AttributeError:
            w, _ = draw.textsize(texto, font=font)
        x_pos = (width - w) / 2
        draw.text((x_pos, y_pos), texto, fill=fill_color, font=font)
        
    # Desenha "Energia" e "Solar"
    desenhar_texto_centralizado("Energia", 640, font_grande, (255, 255, 255, 255))
    desenhar_texto_centralizado("Solar", 800, font_grande, (255, 255, 255, 255))
    
    # Desenha "Agro Rural" na caixa laranja
    texto_caixa = "Agro Rural"
    try:
        bbox_c = draw.textbbox((0, 0), texto_caixa, font=font_caixa)
        w_c = bbox_c[2] - bbox_c[0]
        h_c = bbox_c[3] - bbox_c[1]
    except AttributeError:
        w_c, h_c = draw.textsize(texto_caixa, font=font_caixa)
        
    x_c = 220 + (740 - w_c) / 2
    y_c = 1004 + (165 - h_c) / 2 - 10 # Ajuste vertical leve
    draw.text((x_c, y_c), texto_caixa, fill=(255, 255, 255, 255), font=font_caixa)
    
    # 9. Converte para RGB e salva como JPEG
    img_saida = img_final.convert("RGB")
    img_saida.save(saida_path, "JPEG", quality=95)
    
    img_modelo.close()
    img_agro.close()
    print(f"Nova arte criada com sucesso e salva em: {saida_path}")

if __name__ == "__main__":
    criar_arte_agro_limpa()
