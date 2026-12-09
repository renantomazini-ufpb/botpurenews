from pathlib import Path
import sys
import os
#calado, copilot
BASE_DIR = Path(__file__).resolve().parent.parent.parent
scripts_dir = BASE_DIR / "program" / "scripts"
sys.path.insert(0, str(scripts_dir))


from gameDesign import generate_dada_game


def post_new_game():
    from atproto import Client, models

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
            print(f"Enviando imagem: {caminho_imagem.name} com Alt Text...")
            

            with open(caminho_imagem, "rb") as f:
                img_data = f.read()

            upload_result = client.upload_blob(img_data)

            images_embed = models.AppBskyEmbedImages.Main(
                images=[
                    models.AppBskyEmbedImages.Image(
                        alt=alt_text if alt_text else "Imagem sobre desenvolvimento de jogos.",
                        image=upload_result.blob
                    )
                ]
            )

         
            client.com.atproto.repo.create_record(
                models.ComAtprotoRepoCreateRecord.Data(
                    repo=client.me.did,
                    collection='app.bsky.feed.post',
                    record=models.AppBskyFeedPost.Main(
                        text=toot_texto,
                        created_at=client.get_current_time_iso(),
                        embed=images_embed
                    )
                )
            )
        else:
        
            print("Imagem não encontrada ou vazia. Enviando post apenas em texto...")
            client.send_post(toot_texto)

        print("Jogo anunciado com sucesso no Bluesky!")

    except Exception as e:
        print("Erro ao publicar o jogo no Bluesky:", e)


if __name__ == "__main__":
    post_new_game()
