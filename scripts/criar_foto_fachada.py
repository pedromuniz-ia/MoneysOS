import os
import sys
from PIL import Image
import piexif

sys.path.append('scripts')
import processar_gmb_images

def processar_fachada():
    origem = "dados/fotos-originais/goiania/2026-04-20 (1).webp"
    destino = "saidas/GMB-fotos-prontas/empresa-energia-solar-goiania-fachada.jpg"
    
    if not os.path.exists(origem):
        print(f"Erro: Arquivo original de fachada nao encontrado: {origem}")
        return
        
    print("Iniciando processamento da foto de vitrine/fachada...")
    
    # 1. Abre a imagem WebP
    img = Image.open(origem).convert("RGB")
    width, height = img.size # 680 x 382
    
    # 2. Recorta em formato quadrado 1:1 focado no banner/fachada
    # Usaremos X de 200 a 582, e Y de 0 a 382
    left = 200
    top = 0
    right = 582
    bottom = 382
    
    img_cropped = img.crop((left, top, right, bottom))
    
    # 3. Redimensiona para 1080x1080 para alta definicao no GMB
    img_1080 = img_cropped.resize((1080, 1080), Image.Resampling.LANCZOS)
    
    # 4. Salva como JPG
    img_1080.save(destino, "JPEG", quality=95)
    img.close()
    img_cropped.close()
    img_1080.close()
    print("[OK] Imagem recortada, redimensionada para 1080x1080 e salva como JPG.")
    
    # 5. Aplica Geotagging de Goiania e SEO completo do Michael Alves
    # Coordenadas: lat -16.686891, lon -49.264789
    titulo = "Sede Oficial da Fort+ Energia Solar - Goiânia".encode('utf-16-le')
    assunto = "Fachada do escritório de engenharia e instalação de placas solares".encode('utf-16-le')
    keywords = "empresa de energia solar em Goiânia;energia solar residencial;placas solares;fort+ energia solar;instalação de energia solar".encode('utf-16-le')
    autor = "Fort+ Energia Solar".encode('utf-16-le')
    
    exif_dict = piexif.load(destino)
    
    # Injeta metadados de SEO
    exif_dict['0th'][piexif.ImageIFD.XPTitle] = titulo
    exif_dict['0th'][piexif.ImageIFD.XPSubject] = assunto
    exif_dict['0th'][piexif.ImageIFD.XPKeywords] = keywords
    exif_dict['0th'][piexif.ImageIFD.XPAuthor] = autor
    exif_dict['0th'][piexif.ImageIFD.Rating] = 5
    exif_dict['0th'][piexif.ImageIFD.RatingPercent] = 99
    
    # Injeta GPS
    lat_racionais, lat_ref = processar_gmb_images.converter_para_racionais_exif(-16.686891, ('S', 'N'))
    lon_racionais, lon_ref = processar_gmb_images.converter_para_racionais_exif(-49.264789, ('W', 'E'))
    
    gps_ifd = {
        piexif.GPSIFD.GPSLatitudeRef: lat_ref.encode('utf-8'),
        piexif.GPSIFD.GPSLatitude: lat_racionais,
        piexif.GPSIFD.GPSLongitudeRef: lon_ref.encode('utf-8'),
        piexif.GPSIFD.GPSLongitude: lon_racionais,
    }
    exif_dict['GPS'] = gps_ifd
    
    exif_bytes = piexif.dump(exif_dict)
    piexif.insert(exif_bytes, destino)
    print("[OK] SEO completo e Geotagging de Goiânia aplicados com sucesso.")
    print(f"Resultado salvo em: {destino}")

if __name__ == "__main__":
    processar_fachada()
