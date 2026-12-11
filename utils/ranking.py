from constants import RANKING_FILE, RANKING_KEEP

# O ranking fica num arquivo de texto, uma partida por linha:  vacinas;antibioticos;nome
# Ex:
#   20;5;Beto
#   12;8;Ana
# So os RANKING_KEEP primeiros (o podio) ficam salvos: quem sai do podio some do arquivo.
# Linhas antigas no formato "pontos;nome" sao lidas como vacinas, com 0 antibioticos.


def ranking_order(entry):
    """Quem tem mais vacinas fica na frente; no empate, quem tem mais antibioticos."""
    return (entry["vaccines"], entry["antibiotics"])


def load_ranking():
    """Le os recordes salvos, do maior para o menor.
    Ex: [{"name": "Beto", "vaccines": 20, "antibiotics": 5}, ...]"""
    ranking = []
    try:
        with open(RANKING_FILE, encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split(";", 2)
                if len(parts) == 3 and parts[0].isdigit() and parts[1].isdigit():
                    ranking.append({"name": parts[2], "vaccines": int(parts[0]), "antibiotics": int(parts[1])})
                elif len(parts) == 2 and parts[0].isdigit():
                    ranking.append({"name": parts[1], "vaccines": int(parts[0]), "antibiotics": 0})
    except FileNotFoundError:
        return []
    return sorted(ranking, key=ranking_order, reverse=True)


def save_score(name, vaccines, antibiotics):
    """Registra uma partida e devolve a posicao dela no ranking (1 = primeiro lugar)."""
    ranking = load_ranking()
    entry = {"name": name.replace(";", " "), "vaccines": vaccines, "antibiotics": antibiotics}
    ranking.append(entry)
    # sorted e estavel: em caso de empate, quem fez primeiro fica na frente
    ranking = sorted(ranking, key=ranking_order, reverse=True)

    with open(RANKING_FILE, "w", encoding="utf-8") as file:
        for e in ranking[:RANKING_KEEP]:
            file.write(f"{e['vaccines']};{e['antibiotics']};{e['name']}\n")

    return ranking.index(entry) + 1
