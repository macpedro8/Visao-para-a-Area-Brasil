import streamlit as st
import pandas as pd
import os
import base64
from html import escape

# Configuração da Página
st.set_page_config(
    page_title="Visão para a Área Brasil",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Estilização CSS Customizada (Preservando 100% do layout aprovado)
st.markdown("""
<style>
    .stApp {
        background-color: #08111e;
        color: #ffffff;
    }
    [data-testid="stHeader"] { background-color: #08111e; }
    
    .main-title {
        color: #00b4d8 !important;
        font-size: 30px !important;
        font-weight: bold !important;
        letter-spacing: 1.5px;
        margin-bottom: 20px;
    }

    /* ESTILIZAÇÃO DO ST.SEGMENTED_CONTROL */
    div[data-testid="stSegmentedControl"] {
        background-color: #0d1e30 !important;
        padding: 3px !important;
        border-radius: 6px !important;
        border: 1px solid #1a334e !important;
    }

    div[data-testid="stSegmentedControl"] button {
        background-color: transparent !important;
        color: #a0aec0 !important;
        border: none !important;
        border-right: 1px solid #1a334e !important;
        border-radius: 0px !important;
        font-size: 13px !important;
        font-weight: 600 !important;
        padding: 6px 14px !important;
    }

    div[data-testid="stSegmentedControl"] button:last-child {
        border-right: none !important;
    }

    div[data-testid="stSegmentedControl"] button[aria-selected="true"] {
        background-color: #2a1b28 !important;
        color: #ff5252 !important;
        border: 1px solid #ff5252 !important;
        border-radius: 4px !important;
        font-weight: bold !important;
    }
    
    /* ESCONDE 100% DAS BOLINHAS DO ST.RADIO (FALLBACK) */
    div[data-testid="stRadio"] [role="radiogroup"] label {
        background-color: transparent !important;
        color: #a0aec0 !important;
        padding: 6px 14px !important;
        margin: 0px !important;
        border-right: 1px solid #1a334e !important;
        font-size: 13px !important;
        font-weight: 600 !important;
    }

    div[data-testid="stRadio"] [role="radiogroup"] label > div:first-child {
        display: none !important;
        width: 0 !important;
        height: 0 !important;
        margin: 0 !important;
        padding: 0 !important;
    }

    div[data-testid="stRadio"] [role="radiogroup"] {
        background-color: #0d1e30;
        padding: 3px;
        border-radius: 6px;
        border: 1px solid #1a334e;
        display: flex;
        flex-direction: row;
        width: fit-content;
    }

    div[data-testid="stRadio"] [role="radiogroup"] label:has(input:checked) {
        background-color: #2a1b28 !important;
        color: #ff5252 !important;
        border: 1px solid #ff5252 !important;
        border-radius: 4px !important;
    }

    /* Agrupador da Responsabilidade */
    .pillar-box-merged {
        background-color: #0d1e30;
        border-radius: 6px;
        padding: 10px;
        font-weight: bold;
        font-size: 13px;
        text-align: center;
        border: 1px solid #1a334e;
        height: 94px;
        display: flex;
        align-items: center;
        justify-content: center;
        line-height: 1.3;
        box-sizing: border-box;
        margin-bottom: 12px;
    }
    
    .p-viver { color: #e66a21; border-left: 5px solid #e66a21; }
    .p-cuidar { color: #075078; border-left: 5px solid #075078; }
    .p-convidar { color: #50a83e; border-left: 5px solid #50a83e; }
    .p-unir { color: #01b6d0; border-left: 5px solid #01b6d0; }
    
    /* Grade de Cabeçalho */
    .grid-header {
        background-color: #0e2238;
        color: #00b4d8;
        font-weight: bold;
        text-align: center;
        padding: 10px;
        border-radius: 4px;
        font-size: 14px;
        letter-spacing: 1px;
    }
    
    /* Linha do Tópico */
    .topic-row {
        background-color: #0d1e30;
        padding: 0 15px;
        height: 44px;
        border-radius: 4px;
        font-size: 14px;
        font-weight: 600;
        border: 1px solid #1a334e;
        display: flex;
        align-items: center;
        margin-bottom: 6px;
        box-sizing: border-box;
        gap: 12px;
    }

    /* Caixas de Valores */
    .val-box {
        background-color: #122840;
        color: #ffffff;
        text-align: center;
        height: 44px;
        line-height: 44px;
        border-radius: 4px;
        font-size: 17px;
        font-weight: bold;
        border: 1px solid #1e3d60;
        margin-bottom: 6px;
        box-sizing: border-box;
    }

    /* Percentual: cores conforme o atingimento da meta */
    .val-box.percentual-meta-atingida,
    .val-box-falta.percentual-meta-atingida {
        background-color: #123629;
        color: #86efac;
        border-color: #287a50;
    }

    .val-box.percentual-abaixo-meta,
    .val-box-falta.percentual-abaixo-meta {
        background-color: #3a2028;
        color: #ff8a80;
        border-color: #84404a;
    }

    /* Destaque para a coluna Falta */
    .val-box-falta {
        background-color: #122840;
        color: #ffffff;
        text-align: center;
        height: 44px;
        line-height: 44px;
        border-radius: 4px;
        font-size: 17px;
        font-weight: bold;
        border: 1px solid #1e3d60;
        margin-bottom: 6px;
        box-sizing: border-box;
    }
    
    .footer-quote {
        text-align: center;
        color: #8ab4f8;
        font-style: italic;
        margin-top: 30px;
        font-size: 20px;
    }

    /* Uma tabela compartilha a altura de cada linha entre todas as células. */
    .indicators-scroll { width: 100%; overflow-x: auto; }
    .stApp table.indicators-table {
        width: 100%;
        min-width: 800px;
        table-layout: fixed;
        border-collapse: separate;
        border-spacing: 10px 6px;
        border: none;
    }
    .indicators-table th, .indicators-table td { vertical-align: middle; }
    .indicators-table th.grid-header {
        line-height: 1.35;
        overflow-wrap: anywhere;
        text-align: center !important;
    }
    .filter-label {
        text-align: center;
        color: #a0aec0;
        font-size: 12px;
        font-weight: 600;
        margin: 0 0 12px;
    }
    [data-testid="stColumn"]:has(.filter-label) > [data-testid="stVerticalBlock"]
    > [data-testid="stElementContainer"]:has([role="radiogroup"]) {
        align-self: center;
        margin-inline: auto;
        max-width: 100%;
    }
    [data-testid="stColumn"]:has(.filter-label) [role="radiogroup"] {
        justify-content: center;
        flex-wrap: wrap;
        margin-inline: auto;
        max-width: 100%;
    }
    .indicators-table .pillar-box-merged {
        display: table-cell;
        height: auto;
        margin: 0;
        overflow-wrap: anywhere;
    }
    .indicators-table .topic-row,
    .indicators-table .val-box,
    .indicators-table .val-box-falta {
        display: table-cell;
        height: 44px;
        padding: 9px 10px;
        line-height: 1.4;
        margin: 0;
        overflow-wrap: anywhere;
    }
    .indicator-topic-content { display: flex; align-items: center; gap: 12px; }
    .indicator-topic-content span { min-width: 0; color: var(--topic-color); }
    .indicators-table tbody .pillar-box-merged,
    .indicators-table tbody .topic-row,
    .indicators-table tbody .indicator-amount {
        background-color: var(--group-background);
        color: #ffffff;
        border-color: var(--group-background);
    }
    .indicators-table tbody .indicator-topic-content span { color: #ffffff; }

    /* Ações práticas: texto responsivo sobre o fundo do próprio painel. */
    .area-actions {
        position: relative;
        display: grid;
        grid-template-columns: repeat(2, minmax(0, 1fr));
        gap: 24px;
        max-width: 1180px;
        margin: 42px auto 0;
        isolation: isolate;
    }
    .area-action-card {
        position: relative;
        overflow: hidden;
        min-width: 0;
        min-height: 210px;
        padding: 24px 30px;
        border-radius: 20px;
        color: #fff;
        box-sizing: border-box;
    }
    .area-action-card:nth-of-type(odd) { padding-right: 96px; }
    .area-action-card:nth-of-type(even) { padding-left: 112px; }
    .action-baptisms {
        background: #075078;
        --curve-x: calc(100% + 12px);
        --curve-y: calc(100% + 12px);
    }
    .action-attendance {
        background: #e66a21;
        --curve-x: -12px;
        --curve-y: calc(100% + 12px);
    }
    .action-temple {
        background: #01b6d0;
        --curve-x: calc(100% + 12px);
        --curve-y: -12px;
    }
    .action-missionaries {
        background: #50a83e;
        --curve-x: -12px;
        --curve-y: -12px;
    }
    /* Os quatro recortes compartilham o centro do retrato de Cristo. */
    .area-action-card {
        -webkit-mask-image: radial-gradient(circle at var(--curve-x) var(--curve-y), transparent 111px, #000 112px);
        mask-image: radial-gradient(circle at var(--curve-x) var(--curve-y), transparent 111px, #000 112px);
    }
    .area-action-card::after {
        content: "";
        position: absolute;
        width: 240px;
        height: 240px;
        border: 2px solid rgba(255, 255, 255, .9);
        border-radius: 50%;
        box-sizing: border-box;
        pointer-events: none;
    }
    .action-baptisms::after { right: -132px; bottom: -132px; }
    .action-attendance::after { left: -132px; bottom: -132px; }
    .action-temple::after { right: -132px; top: -132px; }
    .action-missionaries::after { left: -132px; top: -132px; }
    .area-action-card h3 {
        color: #fff !important;
        font-size: clamp(19px, 1.7vw, 25px) !important;
        line-height: 1.2;
        padding: 0 !important;
        margin: 0 0 16px;
        font-weight: 750;
    }
    .area-action-heading {
        display: flex;
        align-items: flex-start;
        gap: 16px;
        margin-bottom: 14px;
    }
    .area-action-heading h3 { flex: 1; min-width: 0; margin-bottom: 0; }
    .area-action-icon {
        position: absolute;
        top: 24px;
        right: 18px;
        width: 70px;
        height: 70px;
        flex-shrink: 0;
        object-fit: contain;
        /* Preserva as figuras originais e integra o fundo à cor do bloco. */
        filter: grayscale(1) brightness(.6) contrast(10);
        mix-blend-mode: screen;
    }
    .action-attendance .area-action-icon {
        left: 18px;
        right: auto;
    }
    .action-temple .area-action-icon {
        top: auto;
        bottom: 24px;
    }
    .action-missionaries .area-action-icon {
        top: auto;
        right: auto;
        bottom: 24px;
        left: 18px;
    }
    .area-action-card h3::after {
        content: "";
        display: block;
        width: 64px;
        height: 3px;
        border-radius: 2px;
        background: currentColor;
        margin-top: 12px;
        opacity: .85;
    }
    .area-action-card ul {
        margin: 0;
        padding-left: 19px;
        font-size: 16px;
        line-height: 1.45;
    }
    .area-action-card li + li { margin-top: 8px; }
    .area-christ-portrait {
        position: absolute;
        top: 50%;
        left: 50%;
        transform: translate(-50%, -50%);
        width: 188px;
        height: 188px;
        border: 8px solid #08111e;
        border-radius: 50%;
        overflow: hidden;
        box-sizing: content-box;
        z-index: 1;
        background: #08111e;
    }
    .area-christ-portrait img {
        position: absolute;
        width: 700%;
        max-width: none !important;
        height: auto;
        top: 50%;
        left: 50%;
        transform: translate(-49.62%, -50.72%);
    }
    /* Na horizontal, preserva os quatro quadrantes e o retrato central. */
    @media (max-width: 1100px) and (orientation: landscape) {
        .area-actions { grid-auto-rows: 1fr; margin-top: 30px; }
        .area-christ-portrait { width: 112px; height: 112px; border-width: 6px; }
        .area-action-card {
            min-height: 180px;
            padding: 18px;
            -webkit-mask-image: radial-gradient(circle at var(--curve-x) var(--curve-y), transparent 71px, #000 72px);
            mask-image: radial-gradient(circle at var(--curve-x) var(--curve-y), transparent 71px, #000 72px);
        }
        .area-action-card:nth-of-type(odd) { padding-right: 78px; }
        .area-action-card:nth-of-type(even) { padding-left: 86px; }
        .area-action-card::after { width: 160px; height: 160px; }
        .action-baptisms::after { right: -92px; bottom: -92px; }
        .action-attendance::after { left: -92px; bottom: -92px; }
        .action-temple::after { right: -92px; top: -92px; }
        .action-missionaries::after { left: -92px; top: -92px; }
        .area-action-card h3 { font-size: 18px !important; }
        .area-action-card ul { font-size: 14px; line-height: 1.4; }
        .area-action-icon { width: 48px; height: 48px; }
        .area-action-card h3::after { margin-top: 9px; width: 48px; }
    }
    /* Somente na vertical o retrato aparece acima dos blocos. */
    @media (max-width: 900px) and (orientation: portrait) {
        .area-actions { gap: 16px; margin-top: 30px; }
        .area-christ-portrait {
            position: relative;
            top: auto;
            left: auto;
            transform: none;
            grid-column: 1 / -1;
            justify-self: center;
            margin-bottom: 4px;
            width: 146px;
            height: 146px;
        }
        .area-action-card:nth-of-type(n) {
            padding: 22px;
            min-height: 0;
            -webkit-mask-image: none;
            mask-image: none;
        }
        .area-action-card::after { display: none; }
        .area-action-card h3 { font-size: 22px !important; }
        .area-action-card .area-action-icon {
            position: static;
            width: 58px;
            height: 58px;
        }
    }
    @media (max-width: 600px) and (orientation: portrait) {
        .area-actions { grid-template-columns: minmax(0, 1fr); gap: 14px; }
        .area-action-card { border-radius: 16px; }
        .area-action-card ul { font-size: 16px; }
    }
</style>
""", unsafe_allow_html=True)

# Função para carregar os dados do Excel
@st.cache_data(ttl=60)
def carregar_dados():
    try:
        xls = pd.ExcelFile(os.path.join(os.path.dirname(__file__), "DADOS.xlsx"))
        dfs = []
        for sheet_name in xls.sheet_names:
            temp_df = pd.read_excel(xls, sheet_name=sheet_name)
            temp_df.columns = temp_df.columns.astype(str).str.strip().str.upper()
            dfs.append(temp_df)
        df = pd.concat(dfs, ignore_index=True)
        return df
    except Exception as e:
        st.error(f"Erro ao carregar o arquivo DADOS.xlsx: {e}")
        return pd.DataFrame()

df = carregar_dados()

# Título Principal
st.markdown("<p class='main-title'>VISÃO PARA A ÁREA BRASIL - ESTACA MACEIÓ BRASIL LITORAL</p>", unsafe_allow_html=True)

if not df.empty:
    # Filtros de Seleção (Ano e Unidade)
    col_f1, col_f2 = st.columns([1, 4])
    
    with col_f1:
        st.markdown('<p class="filter-label">ANO</p>', unsafe_allow_html=True)
        anos_disponiveis = sorted(df['ANO'].dropna().unique().astype(int))
        if hasattr(st, "segmented_control"):
            ano_sel = st.segmented_control("ANO", anos_disponiveis, default=anos_disponiveis[0], label_visibility="collapsed")
        else:
            ano_sel = st.radio("ANO", anos_disponiveis, horizontal=True, label_visibility="collapsed")
        
    with col_f2:
        st.markdown('<p class="filter-label">UNIDADE</p>', unsafe_allow_html=True)
        unidades_disponiveis = df['UNIDADES'].dropna().unique().tolist()
        if hasattr(st, "segmented_control"):
            unid_sel = st.segmented_control("UNIDADE", unidades_disponiveis, default=unidades_disponiveis[0], label_visibility="collapsed")
        else:
            unid_sel = st.radio("UNIDADE", unidades_disponiveis, horizontal=True, label_visibility="collapsed")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    if ano_sel is None and len(anos_disponiveis) > 0:
        ano_sel = anos_disponiveis[0]
    if unid_sel is None and len(unidades_disponiveis) > 0:
        unid_sel = unidades_disponiveis[0]
    
    # Filtrar dados
    df_filtrado = df[(df['ANO'] == ano_sel) & (df['UNIDADES'] == unid_sel)]
    
    # Definição dos Grupos e Tópicos
    grupos_responsabilidades = [
        {
            "pilar": "VIVER O EVANGELHO DE JESUS CRISTO",
            "classe": "p-viver",
            "cor": "#e66a21",
            "topicos": [
                {"nome": "Frequência da Reunião Sacramental"},
                {"nome": "Membros Participantes"}
            ]
        },
        {
            "pilar": "CUIDAR DOS NECESSITADOS",
            "classe": "p-cuidar",
            "cor": "#075078",
            "topicos": [
                {"nome": "Membros Retornando"},
                {"nome": "Membros Jejuando"}
            ]
        },
        {
            "pilar": "CONVIDAR TODOS A RECEBER O EVANGELHO",
            "classe": "p-convidar",
            "cor": "#50a83e",
            "topicos": [
                {"nome": "Batismos de Conversos"},
                {"nome": "Missionários Servindo do Brasil", "cor": "#50a83e"}
            ]
        },
        {
            "pilar": "UNIR AS FAMÍLIAS POR TODA A ETERNIDADE",
            "classe": "p-unir",
            "cor": "#01b6d0",
            "topicos": [
                {"nome": "Recomendações para o Templo - Membros com Investidura"},
                {"nome": "Recomendações para o Templo - Membros sem Investidura"}
            ]
        }
    ]

    # Células da mesma linha crescem juntas quando o nome do indicador quebra.
    cabecalhos = ["RESPONSABILIDADES", "INDICADOR / TÓPICO", "META", "ALCANÇADO", "PERCENTUAL", "FALTA / SUPERADO"]
    tabela = ['<div class="indicators-scroll" role="region" aria-label="Metas e resultados por indicador" tabindex="0"><table class="indicators-table">']
    tabela.append('<colgroup><col style="width:17.5%"><col style="width:35%">' + '<col style="width:11.875%">' * 4 + '</colgroup>')
    tabela.append('<thead><tr>' + ''.join(f'<th scope="col" class="grid-header">{titulo}</th>' for titulo in cabecalhos) + '</tr></thead>')
    for grupo in grupos_responsabilidades:
        tabela.append(f'<tbody class="group-{grupo["classe"]}" style="--group-background: {grupo["cor"]}">')
        for indice, topico in enumerate(grupo["topicos"]):
            dado = df_filtrado[df_filtrado['TOPICO'].astype(str).str.strip().str.lower() == topico['nome'].strip().lower()]
            registro = dado.iloc[0] if not dado.empty else None
            meta = registro.get('V. META') if registro is not None else None
            alcancado = registro.get('V. ALCANÇADO') if registro is not None else None
            val_meta = int(meta) if pd.notna(meta) else 0
            val_alc = int(alcancado) if pd.notna(alcancado) else 0
            falta = registro.get('FALTA / SUPERADO') if registro is not None else None
            val_falta = int(falta) if pd.notna(falta) else val_meta - val_alc
            percentual = "—"
            classe = ""
            falta_exibida = str(abs(val_falta))
            if pd.notna(meta) and pd.notna(alcancado) and meta > 0:
                percentual = f"{alcancado / meta:.1%}".replace(".", ",")
                classe = "percentual-meta-atingida" if alcancado >= meta else "percentual-abaixo-meta"
                if alcancado > meta:
                    falta_exibida = f"+{abs(val_falta)}"
            tabela.append('<tr>')
            if indice == 0:
                tabela.append(f'<td rowspan="{len(grupo["topicos"])}" class="pillar-box-merged {grupo["classe"]}">{escape(grupo["pilar"])}</td>')
            cor_topico = topico.get("cor", grupo["cor"])
            tabela.append(f'<td class="topic-row" style="--topic-color: {cor_topico}"><div class="indicator-topic-content"><span>{escape(topico["nome"])}</span></div></td>')
            tabela.append(f'<td class="val-box indicator-amount">{val_meta}</td><td class="val-box indicator-amount">{val_alc}</td>')
            tabela.append(f'<td class="val-box {classe}">{percentual}</td><td class="val-box-falta {classe}">{falta_exibida}</td>')
            tabela.append('</tr>')
        tabela.append('</tbody>')
    tabela.append('</table></div>')
    st.markdown(''.join(tabela), unsafe_allow_html=True)

# Ações práticas, antes da citação. O retrato original é enquadrado com CSS,
# mantendo a imagem de referência intacta e sem exibir seu fundo externo.
arquivos_acoes = [
    "Referencia_acoes_area.png", "Acao_batismos.png", "Acao_frequencia.png",
    "Acao_templo.png", "Acao_missionarios.png",
]
imagens_acoes = {}
for nome_arquivo in arquivos_acoes:
    caminho = os.path.join(os.path.dirname(__file__), "Imagens", nome_arquivo)
    try:
        with open(caminho, "rb") as arquivo:
            imagens_acoes[nome_arquivo] = base64.b64encode(arquivo.read()).decode("ascii")
    except FileNotFoundError:
        pass

imagens_ausentes = [nome for nome in arquivos_acoes if nome not in imagens_acoes]
if imagens_ausentes:
    st.warning(
        "Algumas imagens não foram encontradas. Envie a pasta Imagens para o "
        "mesmo diretório do app.py no GitHub, mantendo os nomes dos arquivos. "
        "Arquivos ausentes: " + ", ".join(imagens_ausentes)
    )

retrato_base64 = imagens_acoes.get("Referencia_acoes_area.png")
retrato_html = (
    f'<div class="area-christ-portrait"><img src="data:image/png;base64,{retrato_base64}" '
    'alt="Jesus Cristo, ao centro das ações da Visão para a Área" /></div>'
    if retrato_base64 else ""
)

def figura_acao(nome_arquivo, descricao):
    conteudo = imagens_acoes.get(nome_arquivo)
    if conteudo is None:
        return ""
    return f'<img class="area-action-icon" src="data:image/png;base64,{conteudo}" alt="{descricao}" />'

st.markdown(f"""
<section class="area-actions" aria-label="Ações práticas da Visão para a Área">
{retrato_html}
<article class="area-action-card action-baptisms">
<div class="area-action-heading"><h3>Batismos de Conversos</h3>{figura_acao("Acao_batismos.png", "Símbolo do batismo")}</div>
<ul><li>Reunião de coordenação missionária semanal</li><li>Ninguém senta sozinho</li></ul>
</article>
<article class="area-action-card action-attendance">
<div class="area-action-heading"><h3>Frequência Sacramental</h3>{figura_acao("Acao_frequencia.png", "Bandeja do sacramento")}</div>
<ul><li>Resgate e fortalecimento de membros menos ativos por meio da ministração</li><li>Centros de força</li></ul>
</article>
<article class="area-action-card action-temple">
<div class="area-action-heading"><h3>Recomendação para o Templo</h3>{figura_acao("Acao_templo.png", "Símbolo do templo")}</div>
<ul><li>Preparar jovens e recém-conversos para investidura</li><li>Caravanas regulares ao Templo</li></ul>
</article>
<article class="area-action-card action-missionaries">
<div class="area-action-heading"><h3>Missionários Servindo</h3>{figura_acao("Acao_missionarios.png", "Símbolo dos missionários")}</div>
<ul><li>Frequência aos Seminários e Institutos</li><li>Chamado de coordenador missionário</li></ul>
</article>
</section>
""", unsafe_allow_html=True)

# Rodapé
st.markdown("<p class='footer-quote'>\"Eu plantei; Apolo regou; mas Deus deu o crescimento.\" (1 Coríntios 3:6)</p>", unsafe_allow_html=True)
