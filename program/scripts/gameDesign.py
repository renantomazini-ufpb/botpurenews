from pathlib import Path
import random
import re
import unicodedata


BASE_DIR = Path(__file__).resolve().parent.parent
GAMES_DIR = BASE_DIR / "wordsData" / "games"
IMAGES_DIR = GAMES_DIR / "images" 


def normalize(text):
    text = unicodedata.normalize("NFD", text.lower())
    return "".join(c for c in text if unicodedata.category(c) != "Mn")


def load_file(file_name):
    path = GAMES_DIR / file_name
    if not path.exists():
        print(f"Não existe: {path}")
        return []
    with open(path, "r", encoding="utf-8") as f:
        return [l.strip() for l in f if l.strip() and not l.startswith("#")]


def load_alt_text(image_name):
    alt_file_path = IMAGES_DIR / "alts.txt"
    if not alt_file_path.exists():
        print(f"Arquivo alts.txt não encontrado em: {alt_file_path}")
        return ""

    match = re.search(r"\((\d+)\)", image_name)
    if not match:
        print(f"O nome do arquivo '{image_name}' não possui o padrão numérico 'img (X).jpg'")
        return ""
        
    numero_alvo = match.group(1)
    prefixo_procurado = f"{numero_alvo}."

    with open(alt_file_path, "r", encoding="utf-8") as f:
        for line in f:
            linha_limpa = line.strip()
            if linha_limpa.startswith(prefixo_procurado):
                alt_tratado = linha_limpa[len(prefixo_procurado):].strip()
                return alt_tratado
                
    print(f"Alt text número {numero_alvo} não foi encontrado dentro de alts.txt")
    return ""


def split_game_name(name):
    name = re.sub(r"\b(20\d\d|\d|II|III|IV|V|X|DX|Turbo|Enhanced)\s*$", "", name).strip()
    
    parts = [p.strip() for p in re.split(r"[:;\-–]", name) if p.strip()]
    if len(parts) >= 2:
        return parts[0], parts[-1]

    words = name.split()
    if len(words) >= 3:
        mid = len(words) // 2
        return " ".join(words[:mid]), " ".join(words[mid:])

    return name, name


def get_random_image():
    #calaboca copilot
    if not IMAGES_DIR.exists():
        print(f"Pasta de imagens não encontrada em: {IMAGES_DIR}")
        return None
    
    valid_extensions = {".png", ".jpg", ".jpeg", ".gif", ".webp"}
    images = [p for p in IMAGES_DIR.iterdir() if p.suffix.lower() in valid_extensions and p.name != "alts.txt"]
    return random.choice(images) if images else None


def generate_dada_game():
    titulos = load_file("titulos.txt")
    estudios = load_file("estudios.txt")
    plataformas = load_file("plataformas.txt")
    tags = load_file("tags.txt")

    if len(titulos) < 2:
        titulos = ["Chroma Squad", "Cyberpunk 2077", "171", "Metal Gear Solid"]
    if not estudios:
        estudios = ["JoyMasher"]
    if not plataformas:
        plataformas = ["PC", "PlayStation 5", "Nintendo Switch"]
    if not tags:
        tags = ["Ação", "Indie", "Retro"]

    for _ in range(100):
        g1, g2 = random.sample(titulos, 2)
        p1, _ = split_game_name(g1)
        _, p2 = split_game_name(g2)

        p1 = p1.strip().title()
        p2 = p2.strip()

        if p1 and p2 and p1.lower() != p2.lower():
            if random.random() < 0.3:
                new_title = f"{p1} - {p2.capitalize()}"
            else:
                connector = random.choice(["","","", " X", " &", " Simulator","-", " 2", " 3", " 4", " 5","2077"," The", " official", "", " GOTY "])
                new_title = f"{p1}{connector} {p2}"
            if random.random() < 0.2:
                new_title = new_title + " remastered"
            if random.random() < 0.2:
                new_title = new_title + " remake"
            new_title = re.sub(r"\s+", " ", new_title).strip()

            estudio = random.choice(estudios)
            

            trimestre = random.choice(["Q1", "Q2", "Q3", "Q4"])
            ano = random.randint(2027, 2047)
            lancamento = f"{trimestre} de {ano}"

            qtd_plat = min(random.randint(1, 4), len(plataformas))
            chosen_plats = ", ".join(random.sample(plataformas, qtd_plat))
            
            qtd_tags = min(random.randint(1, 4), len(tags))
            chosen_tags = " ".join([f"#{normalize(t).replace(' ', '')}" for t in random.sample(tags, qtd_tags)])


            output = (
                f"Anunciado novo jogo: {new_title}\n"
                f"Publicado por: {estudio}\n"
                f"Lançamento: {lancamento}\n"
                f"Plataformas: {chosen_plats}\n"
                f"{chosen_tags}"
            )

            if len(output) <= 255:
                image_path = get_random_image()
                alt_text = ""
                if image_path:
                    alt_text = load_alt_text(image_path.name)
                return output, image_path, alt_text

    return "📢 Anunciado novo jogo: Chroma 171\n🏢 Publicado por: Behold\n📅 Lançamento: Q1 de 2027\n🕹️ Plataformas: PC\n#indie", None, ""


if __name__ == "__main__":
    toot_texto, caminho_imagem, alt_imagem = generate_dada_game()
    print("--- IMAGEM SELECIONADA ---")
    print(caminho_imagem)
    print("\n--- ALT TEXT DA IMAGEM ---")
    print(alt_imagem)
    print("\n--- TEXTO DO TOOT ---")
    print(toot_texto)
