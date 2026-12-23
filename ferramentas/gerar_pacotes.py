#!/usr/bin/env python3
"""Gera os pacotes da skill a partir da pasta fonte/.

Edite só a pasta fonte/. Depois rode:
    python3 ferramentas/gerar_pacotes.py          # gera os pacotes
    python3 ferramentas/gerar_pacotes.py --check  # confere se estão atualizados

Marcações usadas na fonte:
    <!--muse--> ... <!--/muse-->        linhas que só vão para o pacote do Muse
    <!--prompts--> ... <!--/prompts-->  linhas que só vão para Claude e ChatGPT
    {{muse:texto||prompts:texto}}        trecho diferente dentro da mesma linha
    {{GER}}                              "Muse" ou "the chosen generator"
"""
import io
import re
import sys
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FONTE = RAIZ / "fonte"
VERSAO = (FONTE / "versao.txt").read_text(encoding="utf-8").strip()

DESCRICAO_PROMPTS = (
    "Write ready-to-copy image and video prompts, for the generator the user "
    "chooses (Flow, Kling, Muse or another), to create original anthropomorphic "
    "ingredient characters from dishes of any country and funny gross-out "
    "assembly videos with them, guided by a questionnaire, fixed camera and lens, "
    "start frame check and take by take chaining. Use when the user wants food "
    "characters, funny food videos or prompts for them."
)

ALVOS = {
    "muse": {
        "pasta": RAIZ / "personagem_ingrediente",
        "arquivos": [
            "SKILL.md",
            "README-instalacao.md",
            "references/consistencia-e-storyboard.md",
            "references/questionarios-e-templates.md",
            "references/geradores.md",
        ],
        "ger": "Muse",
        "zip": None,
    },
    "prompts": {
        "pasta": RAIZ / "pacotes" / "claude-chatgpt" / "personagem-ingrediente",
        "arquivos": [
            "SKILL.md",
            "references/consistencia-e-storyboard.md",
            "references/questionarios-e-templates.md",
            "references/geradores.md",
        ],
        "ger": "the chosen generator",
        "zip": RAIZ / "pacotes" / "personagem-ingrediente-claude-chatgpt.zip",
    },
}

INLINE = re.compile(r"\{\{muse:(.*?)\|\|prompts:(.*?)\}\}", re.S)


def processar(texto, alvo, ger, nome):
    saida, dentro = [], None
    for n, linha in enumerate(texto.split("\n"), 1):
        m = re.fullmatch(r"<!--(/?)(muse|prompts)-->", linha.strip())
        if m:
            fecha, tipo = m.group(1) == "/", m.group(2)
            if fecha != (dentro == tipo) or (not fecha and dentro):
                sys.exit(f"{nome}:{n}: marcação fora de ordem: {linha.strip()}")
            dentro = None if fecha else tipo
            continue
        if dentro is None or dentro == alvo:
            saida.append(linha)
    if dentro:
        sys.exit(f"{nome}: bloco <!--{dentro}--> sem fechamento")
    resultado = "\n".join(saida)
    resultado = INLINE.sub(lambda m: m.group(1) if alvo == "muse" else m.group(2), resultado)
    resultado = resultado.replace("{{GER}}", ger)
    resto = re.search(r"\{\{|\}\}|<!--/?(muse|prompts)-->", resultado)
    if resto:
        sys.exit(f"{nome}: marcação não reconhecida perto de: {resultado[resto.start():resto.start()+60]!r}")
    return resultado


def montar():
    pacotes = {}
    for alvo, cfg in ALVOS.items():
        arquivos = {}
        for rel in cfg["arquivos"]:
            texto = (FONTE / rel).read_text(encoding="utf-8")
            arquivos[rel] = processar(texto, alvo, cfg["ger"], rel)
        if alvo == "muse":
            yaml = (FONTE / "muse-skill.yaml").read_text(encoding="utf-8")
            arquivos["skill.yaml"] = re.sub(r'^version: ".*"$', f'version: "{VERSAO}"', yaml, flags=re.M)
        else:
            frente = (
                "---\n"
                "name: personagem-ingrediente\n"
                f'description: "{DESCRICAO_PROMPTS}"\n'
                "license: CC-BY-NC-4.0\n"
                "metadata:\n"
                '  author: "Alessandro Katayama"\n'
                f'  version: "{VERSAO}"\n'
                "---\n\n"
            )
            assert len(DESCRICAO_PROMPTS) <= 1024
            arquivos["SKILL.md"] = frente + arquivos["SKILL.md"]
        pacotes[alvo] = arquivos
    return pacotes


def zip_bytes(nome_pasta, arquivos):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for rel in sorted(arquivos):
            info = zipfile.ZipInfo(f"{nome_pasta}/{rel}", date_time=(2026, 1, 1, 0, 0, 0))
            info.external_attr = 0o644 << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, arquivos[rel].encode("utf-8"))
    return buf.getvalue()


def main():
    checar = "--check" in sys.argv
    erros = []
    for alvo, arquivos in montar().items():
        cfg = ALVOS[alvo]
        saidas = {cfg["pasta"] / rel: texto.encode("utf-8") for rel, texto in arquivos.items()}
        if cfg["zip"]:
            saidas[cfg["zip"]] = zip_bytes(cfg["pasta"].name, arquivos)
        existentes = {p for p in cfg["pasta"].rglob("*") if p.is_file()}
        sobrando = existentes - set(saidas)
        for caminho, dados in saidas.items():
            if checar:
                if not caminho.exists() or caminho.read_bytes() != dados:
                    erros.append(str(caminho.relative_to(RAIZ)))
            else:
                caminho.parent.mkdir(parents=True, exist_ok=True)
                caminho.write_bytes(dados)
        for caminho in sobrando:
            if checar:
                erros.append(f"sobrando: {caminho.relative_to(RAIZ)}")
            else:
                caminho.unlink()
    if checar and erros:
        print("Pacotes desatualizados. Rode: python3 ferramentas/gerar_pacotes.py")
        print("\n".join(erros))
        sys.exit(1)
    print("Pacotes conferidos." if checar else f"Pacotes gerados, versão {VERSAO}.")


if __name__ == "__main__":
    main()
