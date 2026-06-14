import os
import shutil
from pathlib import Path

PASTA_DOWNLOADS = Path.home() / "Downloads"

PASTAS = {
    "Imagens": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
    "Documentos": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx", ".csv"],
    "Vídeos": [".mp4", ".mkv", ".avi", ".mov", ".wmv"],
    "Músicas": [".mp3", ".wav", ".flac", ".m4a"],
    "Compactados": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Executáveis": [".exe", ".msi", ".bat"],
    "Programação": [".py", ".js", ".html", ".css", ".json", ".ipynb"]
}

def organizar():
    print(f"🔍 Analisando a pasta: {PASTA_DOWNLOADS}\n")
    arquivos_movidos = 0
    
    for arquivo in PASTA_DOWNLOADS.iterdir():
        if arquivo.is_dir() or arquivo.name == "main.py":
            continue
            
        extensao = arquivo.suffix.lower()
        movido = False
        
        for pasta, extensoes in PASTAS.items():
            if extensao in extensoes:
                pasta_destino = PASTA_DOWNLOADS / pasta
                pasta_destino.mkdir(exist_ok=True)
                
                try:
                    shutil.move(str(arquivo), str(pasta_destino))
                    print(f"✅ {arquivo.name} -> {pasta}/")
                    arquivos_movidos += 1
                    movido = True
                    break
                except Exception as e:
                    print(f"❌ Erro ao mover {arquivo.name}: {e}")

        if not movido:
            pasta_outros = PASTA_DOWNLOADS / "Outros"
            pasta_outros.mkdir(exist_ok=True)
            try:
                shutil.move(str(arquivo), str(pasta_outros))
                print(f"✅ {arquivo.name} -> Outros/")
                arquivos_movidos += 1
            except Exception as e:
                print(f"❌ Erro ao mover {arquivo.name}: {e}")

    print(f"\n🎉 Pronto! {arquivos_movidos} arquivos organizados.")

if __name__ == "__main__":
    organizar()
