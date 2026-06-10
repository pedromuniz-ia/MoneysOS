import os
import sys

# Carregar variáveis de ambiente do .env na raiz se existir
env_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '.env')
if os.path.exists(env_path):
    with open(env_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith('#') and '=' in line:
                k, v = line.split('=', 1)
                os.environ[k.strip()] = v.strip().strip('"').strip("'")

# Verificar se temos a chave de API
api_key = os.environ.get('ASSEMBLYAI_API_KEY')
if not api_key:
    print("ERRO: ASSEMBLYAI_API_KEY não encontrada no arquivo .env ou nas variáveis de ambiente.")
    print("Por favor, adicione ASSEMBLYAI_API_KEY=sua_chave no arquivo .env na raiz do projeto.")
    sys.exit(1)

import assemblyai as aai
aai.settings.api_key = api_key

audio_file = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    'marketing', 'CRIATIVO_INHUMAS.mp3'
)

if not os.path.exists(audio_file):
    print(f"ERRO: Arquivo de áudio não encontrado em: {audio_file}")
    sys.exit(1)

print(f"Enviando {audio_file} para transcrição no AssemblyAI...")

try:
    config = aai.TranscriptionConfig(
        language_code="pt",  # Força o português para maior precisão
        speaker_labels=False
    )
    
    transcriber = aai.Transcriber()
    transcript = transcriber.transcribe(audio_file, config=config)
    
    if transcript.status == aai.TranscriptStatus.error:
        print(f"Falha na transcrição: {transcript.error}")
        sys.exit(1)
        
    print("\nTranscrição concluída com sucesso!")
    print("=" * 40)
    print(transcript.text)
    print("=" * 40)
    
    # Salvar resultado
    output_path = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        'marketing', 'transcricao_inhumas.txt'
    )
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(transcript.text)
    print(f"Transcrição salva em: {output_path}")

except Exception as e:
    print(f"Ocorreu um erro: {str(e)}")
    sys.exit(1)
