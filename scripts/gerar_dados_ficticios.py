"""Gera uma base fictícia de abordagens operacionais.

Reproduz a estrutura e os totais gerais de Dados/abordagens_ficticias.csv
(total, instrutores, tipos, uso do aplicativo, motivos e abordagens por mês).
As linhas são sorteadas, então não são idênticas às do arquivo publicado.

Uso:
    python scripts/gerar_dados_ficticios.py
    python scripts/gerar_dados_ficticios.py --saida outro_arquivo.csv
"""
import argparse
import calendar
import csv
import random
from datetime import date, datetime, timedelta
from pathlib import Path

SEMENTE = 42
RAIZ = Path(__file__).resolve().parent.parent

INSTRUTORES = {"Instrutor A": 265, "Instrutor B": 269, "Instrutor C": 166}
TIPOS = {
    "Excesso de velocidade": 205,
    "Frenagem brusca": 179,
    "Uso de celular": 143,
    "Cinto de segurança": 109,
    "Fadiga": 64,
}
# "" significa que o motorista utiliza o aplicativo
MOTIVOS = {
    "": 471,
    "Não conhecia o aplicativo": 64,
    "Esqueceu a senha": 54,
    "Celular sem memória": 46,
    "Sem internet no celular": 43,
    "Problema no cadastro": 22,
}
ABORDAGENS_POR_MES = {
    (2025, 11): 46,
    (2025, 12): 68,
    (2026, 1): 66,
    (2026, 2): 47,
    (2026, 3): 71,
    (2026, 4): 52,
    (2026, 5): 43,
    (2026, 6): 48,
    (2026, 7): 68,
    (2026, 8): 70,
    (2026, 9): 59,
    (2026, 10): 62,
}
TOTAL_MOTORISTAS = 250
REINCIDENTES = [27, 13, 12, 8, 8]  # abordagens dos cinco mais abordados

NOMES = [
    "Adriano", "Alexandre", "Anderson", "André", "Bruno", "Carlos", "Cristiano",
    "Daniel", "Eduardo", "Elias", "Fernando", "Gustavo", "Jefferson", "João",
    "Leandro", "Marcos", "Márcio", "Mateus", "Nelson", "Pedro", "Rafael",
    "Reginaldo", "Renato", "Ricardo", "Roberto", "Sérgio", "Thiago", "Valdir",
    "Vinícius", "Wagner",
]
SOBRENOMES = [
    "Almeida", "Andrade", "Araújo", "Barbosa", "Batista", "Cardoso", "Carvalho",
    "Castro", "Correia", "Costa", "Dias", "Farias", "Freitas", "Gomes",
    "Machado", "Martins", "Mendes", "Miranda", "Monteiro", "Moura",
    "Nascimento", "Nunes", "Oliveira", "Pinto", "Ramos", "Ribeiro", "Rocha",
    "Rodrigues", "Silva", "Souza", "Teixeira", "Vieira",
]
COLUNAS = [
    "Carimbo de data/hora", "Data da abordagem", "Instrutor",
    "Chapa do motorista", "Nome do motorista", "Tipo de abordagem",
    "Utiliza o aplicativo", "Motivo se não utiliza", "E-mail",
]


def embaralhar(contagens):
    """Transforma {valor: quantidade} em uma lista embaralhada."""
    lista = [valor for valor, qtd in contagens.items() for _ in range(qtd)]
    random.shuffle(lista)
    return lista


def sortear_motoristas(total):
    """Devolve um (chapa, nome) para cada abordagem."""
    nomes = random.sample([f"{n} {s}" for n in NOMES for s in SOBRENOMES], TOTAL_MOTORISTAS)
    motoristas = list(zip(random.sample(range(1000, 1700), TOTAL_MOTORISTAS), nomes))

    vezes = [1] * TOTAL_MOTORISTAS
    vezes[:len(REINCIDENTES)] = REINCIDENTES
    # distribui o restante sem ultrapassar o quinto mais abordado
    while sum(vezes) < total:
        i = random.randrange(len(REINCIDENTES), TOTAL_MOTORISTAS)
        if vezes[i] < REINCIDENTES[-1] - 1:
            vezes[i] += 1

    lista = [m for m, qtd in zip(motoristas, vezes) for _ in range(qtd)]
    random.shuffle(lista)
    return lista


def sortear_momentos():
    """Datas em dias úteis e sábados, com registro no mesmo dia ou no seguinte."""
    momentos = []
    for (ano, mes), qtd in ABORDAGENS_POR_MES.items():
        dias = [date(ano, mes, d) for d in range(1, calendar.monthrange(ano, mes)[1] + 1)]
        dias = [d for d in dias if d.weekday() < 6]
        for _ in range(qtd):
            dia = random.choice(dias)
            atraso = 1 if random.random() < 0.2 and dia.day < dias[-1].day else 0
            registro = datetime.combine(dia + timedelta(days=atraso), datetime.min.time())
            registro += timedelta(seconds=random.randrange(9 * 3600, 19 * 3600))
            momentos.append((registro, dia))
    return sorted(momentos)


def gerar():
    random.seed(SEMENTE)
    total = sum(INSTRUTORES.values())
    linhas = zip(
        sortear_momentos(), embaralhar(INSTRUTORES), sortear_motoristas(total),
        embaralhar(TIPOS), embaralhar(MOTIVOS),
    )
    for (registro, dia), instrutor, (chapa, nome), tipo, motivo in linhas:
        yield [
            registro.strftime("%d/%m/%Y %H:%M:%S"), dia.strftime("%d/%m/%Y"),
            instrutor, chapa, nome, tipo, "Não" if motivo else "Sim", motivo,
            instrutor.lower().replace(" ", ".") + "@exemplo.com",
        ]


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--saida", type=Path, default=RAIZ / "Dados" / "abordagens_geradas.csv")
    saida = parser.parse_args().saida

    with saida.open("w", encoding="utf-8-sig", newline="") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(COLUNAS)
        escritor.writerows(gerar())
    print(f"Arquivo gerado: {saida}")


if __name__ == "__main__":
    main()
