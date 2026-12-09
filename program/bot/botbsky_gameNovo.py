from pathlib import Path
import sys
import os


BASE_DIR = Path(__file__).resolve().parent.parent.parent
scripts_dir = BASE_DIR / "program" / "scripts"
sys.path.insert(0, str(scripts_dir))

# calado, copilot
from gameDesign import generate_dada_game


def post_new_game():
    from atproto import Client

    client = Client()

    user = os.environ.get("BSKY_USER")
    password = os.environ.get("BSKY_PASS")

    if not user or not password:
        raise ValueError("Credenciais do Bluesky não encontradas no ambiente.")

    client.login(user, password)

    toot_texto, caminho_imagem, alt_text = generate_dada_game()
    print("--- Gerando Post ---")
    print(toot_texto)

    try:

        if caminho_imagem and caminho_imagem.exists():
            print(f"Enviando imagem de forma nativa: {caminho_imagem.name} com Alt Text...")
            

            with open(caminho_imagem, "rb") as f:
                img_data = f.read()

     
            client.send_image(
                text=toot_texto,
                image=img_data,
                image_alt=alt_text if alt_text else "Imagem sobre desenvolvimento de jogos."
            )
        else:
       
            print("Imagem não encontrada ou vazia. Enviando post apenas em texto...")
            client.send_post(toot_texto)

        print("Jogo anunciado com sucesso no Bluesky!")

    except Exception as e:
        print("Erro ao publicar o jogo no Bluesky:", e)


if __name__ == "__main__":
    post_new_game()
