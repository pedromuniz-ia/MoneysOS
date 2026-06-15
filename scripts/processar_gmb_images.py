import os
import shutil
from PIL import Image
import piexif

# Configurações de coordenadas
CIDADES_COORDENADAS = {
    "goiania": {"lat": -16.686891, "lon": -49.264789},
    "goianira": {"lat": -16.495811, "lon": -49.426732},
    "inhumas": {"lat": -16.357833, "lon": -49.497521},
    "trindade": {"lat": -16.649176, "lon": -49.493612},
}

# Mapeamento dos arquivos originais do ChatGPT para o destino com SEO e Geotag
MAPEAMENTO_IMAGENS = [
    {
        "original": "ChatGPT Image Jun 1, 2026, 03_00_47 PM.png",
        "novo_nome": "financiamento-solar-sem-entrada-inhumas.jpg",
        "cidade": "inhumas"
    },
    {
        "original": "ChatGPT Image Jun 1, 2026, 03_01_10 PM.png",
        "novo_nome": "instalacao-placas-solares-goianira.jpg",
        "cidade": "goianira"
    },
    {
        "original": "ChatGPT Image Jun 1, 2026, 03_01_17 PM.png",
        "novo_nome": "empresa-energia-solar-goiania-opcao-1.jpg",
        "cidade": "goiania"
    },
    {
        "original": "ChatGPT Image Jun 1, 2026, 03_01_22 PM.png",
        "novo_nome": "empresa-energia-solar-goiania-opcao-2.jpg",
        "cidade": "goiania"
    },
    {
        "original": "ChatGPT Image Jun 1, 2026, 03_01_37 PM.png",
        "novo_nome": "empresa-energia-solar-trindade.jpg",
        "cidade": "trindade"
    }
]

def converter_para_racionais_exif(val, ref_tags):
    """
    Converte um valor decimal de latitude/longitude para o formato
    de frações racionais esperado pelo EXIF.
    """
    if val < 0:
        ref = ref_tags[0]  # 'S' ou 'W'
    else:
        ref = ref_tags[1]  # 'N' ou 'E'
        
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

def processar():
    pasta_saida_raiz = "saidas"
    pasta_fotos_prontas = os.path.join(pasta_saida_raiz, "GMB-fotos-prontas")
    pasta_originais_backup = os.path.join(pasta_saida_raiz, "originais-chatgpt")
    
    os.makedirs(pasta_fotos_prontas, exist_ok=True)
    os.makedirs(pasta_originais_backup, exist_ok=True)
    
    print("=" * 60)
    print("  Processamento de Imagens GMB: Conversão, SEO e Geotagging")
    print("=" * 60)
    
    sucessos = 0
    erros = 0
    
    for item in MAPEAMENTO_IMAGENS:
        caminho_original = os.path.join(pasta_saida_raiz, item["original"])
        
        if not os.path.exists(caminho_original):
            print(f"[-] Arquivo original não encontrado: {item['original']}. Pulando...")
            continue
            
        caminho_destino = os.path.join(pasta_fotos_prontas, item["novo_nome"])
        cidade_key = item["cidade"]
        coord = CIDADES_COORDENADAS[cidade_key]
        
        print(f"\n[+] Processando: {item['original']}")
        print(f"    -> Cidade: {cidade_key.capitalize()} (Lat: {coord['lat']}, Lon: {coord['lon']})")
        print(f"    -> Novo nome: {item['novo_nome']}")
        
        try:
            # 1. Abrir a imagem PNG e converter para RGB (necessário para salvar como JPEG)
            img = Image.open(caminho_original)
            if img.mode != 'RGB':
                img = img.convert('RGB')
                
            # 2. Salvar como JPEG
            img.save(caminho_destino, "JPEG", quality=95)
            img.close()
            print("    [OK] Convertida para JPEG.")
            
            # 3. Aplicar metadados GPS (Geotag)
            aplicar_geotag(caminho_destino, coord["lat"], coord["lon"])
            print("    [OK] Metadados de Geotagging (GPS) injetados.")
            
            # 4. Mover original PNG para backup para manter a raiz limpa
            caminho_backup = os.path.join(pasta_originais_backup, item["original"])
            shutil.move(caminho_original, caminho_backup)
            print(f"    [OK] Imagem original movida para: {caminho_backup}")
            
            sucessos += 1
        except Exception as e:
            print(f"    [ERRO] no processamento: {e}")
            erros += 1
            
    print("\n" + "=" * 60)
    print(f"Resumo: {sucessos} processadas com sucesso, {erros} falhas.")
    print("=" * 60)

if __name__ == "__main__":
    import sys
    try:
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    except AttributeError:
        pass
    processar()
