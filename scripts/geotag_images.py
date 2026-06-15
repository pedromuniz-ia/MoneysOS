import os
import sys
import random
from PIL import Image
import piexif

# Coordenadas geográficas das cidades de atuação da Fort+ Energia Solar
CIDADES_COORDENADAS = {
    "goiania": {"lat": -16.686891, "lon": -49.264789, "nome_exibicao": "Goiânia"},
    "goianira": {"lat": -16.495811, "lon": -49.426732, "nome_exibicao": "Goianira"},
    "inhumas": {"lat": -16.357833, "lon": -49.497521, "nome_exibicao": "Inhumas"},
    "trindade": {"lat": -16.649176, "lon": -49.493612, "nome_exibicao": "Trindade"},
    "neropolis": {"lat": -16.405298, "lon": -49.219712, "nome_exibicao": "Nerópolis"},
    "aparecida": {"lat": -16.822831, "lon": -49.245312, "nome_exibicao": "Aparecida de Goiânia"},
}

# Palavras-chave para SEO no nome do arquivo
PALAVRAS_CHAVE_SEO = [
    "energia-solar-residencial",
    "instalacao-placas-solares",
    "painel-solar-fotovoltaico",
    "geracao-energia-solar",
    "economia-energia-solar",
    "projeto-solar-residencial",
]

def converter_para_racionais_exif(val, ref_tags):
    """
    Converte um valor decimal de latitude/longitude para o formato
    de frações racionais esperado pelo EXIF.
    """
    if val < 0:
        ref = ref_tags[0] # 'S' ou 'W'
    else:
        ref = ref_tags[1] # 'N' ou 'E'
        
    abs_val = abs(val)
    graus = int(abs_val)
    t1 = (abs_val - graus) * 60
    minutos = int(t1)
    segundos = round((t1 - minutos) * 60, 4)
    
    # Formato de racionais EXIF: (numerador, denominador)
    graus_racional = (graus, 1)
    minutos_racional = (minutos, 1)
    segundos_racional = (int(segundos * 10000), 10000)
    
    return (graus_racional, minutos_racional, segundos_racional), ref

def aplicar_geotag(caminho_imagem, latitude, longitude, titulo=None, assunto=None, keywords=None):
    """
    Injeta as coordenadas GPS especificadas e metadados ricos de SEO (XPTitle, XPSubject, XPKeywords, Rating)
    nos metadados EXIF da imagem conforme as diretrizes avançadas de SEO local.
    """
    exif_dict = piexif.load(caminho_imagem)
    
    # Prepara os dados GPS EXIF
    lat_racionais, lat_ref = converter_para_racionais_exif(latitude, ("S", "N"))
    lon_racionais, lon_ref = converter_para_racionais_exif(longitude, ("W", "E"))
    
    gps_ifd = {
        piexif.GPSIFD.GPSLatitudeRef: lat_ref.encode('utf-8'),
        piexif.GPSIFD.GPSLatitude: lat_racionais,
        piexif.GPSIFD.GPSLongitudeRef: lon_ref.encode('utf-8'),
        piexif.GPSIFD.GPSLongitude: lon_racionais,
    }
    exif_dict["GPS"] = gps_ifd
    
    # Injeta metadados de SEO padrão se não fornecidos
    if not titulo:
        nome_arquivo = os.path.basename(caminho_imagem)
        titulo = nome_arquivo.replace("-", " ").replace(".jpg", "").title() + " - Fort+ Energia Solar"
    if not assunto:
        assunto = "Energia Solar Fotovoltaica em Goiás - Projetos e Instalações"
    if not keywords:
        keywords = "energia solar;placas solares;empresa de energia solar;energia solar goias;fort+ energia solar"
        
    exif_dict['0th'][piexif.ImageIFD.XPTitle] = titulo.encode('utf-16-le')
    exif_dict['0th'][piexif.ImageIFD.XPSubject] = assunto.encode('utf-16-le')
    exif_dict['0th'][piexif.ImageIFD.XPKeywords] = keywords.encode('utf-16-le')
    exif_dict['0th'][piexif.ImageIFD.XPAuthor] = "Fort+ Energia Solar".encode('utf-16-le')
    exif_dict['0th'][piexif.ImageIFD.Rating] = 5
    exif_dict['0th'][piexif.ImageIFD.RatingPercent] = 99
    
    exif_bytes = piexif.dump(exif_dict)
    piexif.insert(exif_bytes, caminho_imagem)

def processar_fotos():
    pasta_origem = os.path.join("dados", "fotos-originais")
    pasta_saida = os.path.join("saidas", "GMB-fotos-prontas")
    
    # Cria as pastas se não existirem
    os.makedirs(pasta_origem, exist_ok=True)
    os.makedirs(pasta_saida, exist_ok=True)
    
    # Cria subpastas por cidade na pasta de origem para facilitar a organização
    for cidade in CIDADES_COORDENADAS.keys():
        os.makedirs(os.path.join(pasta_origem, cidade), exist_ok=True)
        
    print("-" * 50)
    print("      MazyOS — Injetor de GPS & SEO de Imagens GMB")
    print("-" * 50)
    
    # Verifica se há imagens para processar
    imagens_encontradas = False
    for cidade, config in CIDADES_COORDENADAS.items():
        caminho_cidade = os.path.join(pasta_origem, cidade)
        arquivos = [f for f in os.listdir(caminho_cidade) if f.lower().endswith(('.jpg', '.jpeg'))]
        
        if arquivos:
            imagens_encontradas = True
            print(f"\nProcessando {len(arquivos)} foto(s) para {config['nome_exibicao']}...")
            
            for i, arquivo in enumerate(arquivos):
                caminho_original = os.path.join(caminho_cidade, arquivo)
                
                # Gera um nome amigável para SEO
                kw = random.choice(PALAVRAS_CHAVE_SEO)
                novo_nome = f"{kw}-{cidade}-{i+1:02d}.jpg"
                caminho_destino = os.path.join(pasta_saida, novo_nome)
                
                try:
                    # Copia a imagem para o destino
                    img = Image.open(caminho_original)
                    img.save(caminho_destino, quality=95)
                    img.close()
                    
                    # Aplica o geotagging no destino
                    aplicar_geotag(caminho_destino, config["lat"], config["lon"])
                    
                    print(f"  ✓ {arquivo} -> {novo_nome} (Geotagged)")
                except Exception as e:
                    print(f"  ✗ Erro ao processar {arquivo}: {e}")
                    
    if not imagens_encontradas:
        print("\nNenhuma imagem encontrada para processar!")
        print("Coloque as fotos tiradas pelo Adriano em subpastas de:")
        print(f"  {pasta_origem}/")
        print("\nExemplo:")
        print(f"  Coloque fotos de Inhumas em: {os.path.join(pasta_origem, 'inhumas')}/")
        print("  Depois, execute o script novamente para renomeá-las e aplicar o GPS.")
        print("-" * 50)

if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    except AttributeError:
        pass
    processar_fotos()
