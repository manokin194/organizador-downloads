import os
import shutil
import argparse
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

def organizar(dry_run=False):
    if dry_run:
        print("🔍 MODO SIMULAÇÃO - Nenhum arquivo será movido\n")
    else:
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
                
                if dry_run:
                    print(f"📝 Moveria: {arquivo.name} -> {pasta}/")
                else:
                    pasta_destino.mkdir(exist_ok=True)
                    try:
                        shutil.move(str(arquivo), str(pasta_destino))
                        print(f"✅ {arquivo.name} -> {pasta}/")
                    except Exception as e:
                        print(f"❌ Erro ao mover {arquivo.name}: {e}")
                
                arquivos_movidos += 1
                movido = True
                break

        if not movido:
            pasta_outros = PASTA_DOWNLOADS / "Outros"
            if dry_run:
                print(f"📝 Moveria: {arquivo.name} -> Outros/")
            else:
                pasta_outros.mkdir(exist_ok=True)
                try:
                    shutil.move(str(arquivo), str(pasta_outros))
                    print(f"✅ {arquivo.name} -> Outros/")
                except Exception as e:
                    print(f"❌ Erro ao mover {arquivo.name}: {e}")
            arquivos_movidos += 1

    if dry_run:
        print(f"\n📊 Simulação completa! {arquivos_movidos} arquivos seriam organizados.")
    else:
        print(f"\n🎉 Pronto! {arquivos_movidos} arquivos organizados.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Organiza a pasta Downloads por tipo de arquivo")
    parser.add_argument("--dry-run", action="store_true", help="Simula sem mover os arquivos")
    args = parser.parse_args()
    
    organizar(dry_run=args.dry_run)
