import streamlit as st
import pandas as pd
import os
import base64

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
    
    .p-viver { color: #8bc34a; border-left: 5px solid #8bc34a; }
    .p-cuidar { color: #ffb74d; border-left: 5px solid #ffb74d; }
    .p-convidar { color: #4dd0e1; border-left: 5px solid #4dd0e1; }
    .p-unir { color: #ba68c8; border-left: 5px solid #ba68c8; }
    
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

    .topic-icon-img {
        width: 26px;
        height: 26px;
        object-fit: contain;
        flex-shrink: 0;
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
</style>
""", unsafe_allow_html=True)

# Função para carregar imagem da pasta "Imagens" em Base64
def obter_imagem_html(nome_indicador):
    pasta_imagens = os.path.join(os.path.dirname(__file__), "Imagens")
    
    # Procura arquivos compatíveis (.png, .jpg, .jpeg, .svg, .webp)
    extensoes = [".png", ".jpg", ".jpeg", ".svg", ".webp"]
    caminho_encontrado = None
    
    for ext in extensoes:
        caminho_teste = os.path.join(pasta_imagens, f"{nome_indicador}{ext}")
        if os.path.exists(caminho_teste):
            caminho_encontrado = caminho_teste
            break
            
    if caminho_encontrado:
        try:
            with open(caminho_encontrado, "rb") as f:
                dados_encoded = base64.b64encode(f.read()).decode("utf-8")
            ext = os.path.splitext(caminho_encontrado)[1].replace(".", "")
            if ext == "svg":
                mime = "image/svg+xml"
            else:
                mime = f"image/{ext}"
            return f'<img src="data:{mime};base64,{dados_encoded}" class="topic-icon-img" />'
        except Exception:
            return ""
    return ""

# Função para carregar os dados do Excel
@st.cache_data(ttl=60)
def carregar_dados():
    try:
        xls = pd.ExcelFile("DADOS.xlsx")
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
        st.caption("ANO")
        anos_disponiveis = sorted(df['ANO'].dropna().unique().astype(int))
        if hasattr(st, "segmented_control"):
            ano_sel = st.segmented_control("ANO", anos_disponiveis, default=anos_disponiveis[0], label_visibility="collapsed")
        else:
            ano_sel = st.radio("ANO", anos_disponiveis, horizontal=True, label_visibility="collapsed")
        
    with col_f2:
        st.caption("UNIDADE")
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
            "topicos": [
                {"nome": "Frequência da Reunião Sacramental"},
                {"nome": "Membros Participantes"}
            ]
        },
        {
            "pilar": "CUIDAR DOS NECESSITADOS",
            "classe": "p-cuidar",
            "topicos": [
                {"nome": "Membros Retornando"},
                {"nome": "Membros Jejuando"}
            ]
        },
        {
            "pilar": "CONVIDAR TODOS A RECEBER O EVANGELHO",
            "classe": "p-convidar",
            "topicos": [
                {"nome": "Batismos de Conversos"},
                {"nome": "Missionários Servindo do Brasil"}
            ]
        },
        {
            "pilar": "UNIR AS FAMÍLIAS POR TODA A ETERNIDADE",
            "classe": "p-unir",
            "topicos": [
                {"nome": "Recomendações para o Templo - Membros com Investidura"},
                {"nome": "Recomendações para o Templo - Membros sem Investidura"}
            ]
        }
    ]

    # Cabeçalho da Tabela
    col1, col2, col3, col4, col5, col6 = st.columns([2.5, 5, 1.7, 1.7, 1.7, 1.7])
    with col1:
        st.markdown("<div class='grid-header'>RESPONSABILIDADES</div>", unsafe_allow_html=True)
    with col2:
        st.markdown("<div class='grid-header'>INDICADOR / TÓPICO</div>", unsafe_allow_html=True)
    with col3:
        st.markdown("<div class='grid-header'>META</div>", unsafe_allow_html=True)
    with col4:
        st.markdown("<div class='grid-header'>ALCANÇADO</div>", unsafe_allow_html=True)
    with col5:
        st.markdown("<div class='grid-header'>PERCENTUAL</div>", unsafe_allow_html=True)
    with col6:
        st.markdown("<div class='grid-header'>FALTA</div>", unsafe_allow_html=True)
        
    st.markdown("<div style='margin-bottom: 10px;'></div>", unsafe_allow_html=True)

    # Renderização dos Blocos
    for grupo in grupos_responsabilidades:
        col1, col2, col3, col4, col5, col6 = st.columns([2.5, 5, 1.7, 1.7, 1.7, 1.7])
        
        # Coluna 1: Responsabilidade
        with col1:
            st.markdown(
                f"<div class='pillar-box-merged {grupo['classe']}'>{grupo['pilar']}</div>", 
                unsafe_allow_html=True
            )
            
        # Coluna 2: Tópicos carregando imagem da pasta Imagens
        with col2:
            for t in grupo["topicos"]:
                img_tag = obter_imagem_html(t['nome'])
                st.markdown(
                    f"<div class='topic-row'>{img_tag}<span>{t['nome']}</span></div>", 
                    unsafe_allow_html=True
                )
                
        # Coluna 3: Meta
        with col3:
            for t in grupo["topicos"]:
                dado_topico = df_filtrado[df_filtrado['TOPICO'].astype(str).str.strip().str.lower() == t['nome'].strip().lower()]
                val_meta = int(dado_topico['V. META'].values[0]) if not dado_topico.empty and 'V. META' in dado_topico and pd.notna(dado_topico['V. META'].values[0]) else 0
                st.markdown(f"<div class='val-box'>{val_meta}</div>", unsafe_allow_html=True)
                
        # Coluna 4: Alcançado
        with col4:
            for t in grupo["topicos"]:
                dado_topico = df_filtrado[df_filtrado['TOPICO'].astype(str).str.strip().str.lower() == t['nome'].strip().lower()]
                val_alc = int(dado_topico['V. ALCANÇADO'].values[0]) if not dado_topico.empty and 'V. ALCANÇADO' in dado_topico and pd.notna(dado_topico['V. ALCANÇADO'].values[0]) else 0
                st.markdown(f"<div class='val-box'>{val_alc}</div>", unsafe_allow_html=True)

        # Coluna 5: Percentual de atingimento da meta
        with col5:
            for t in grupo["topicos"]:
                dado_topico = df_filtrado[df_filtrado['TOPICO'].astype(str).str.strip().str.lower() == t['nome'].strip().lower()]
                percentual = "—"
                classe_percentual = ""
                if not dado_topico.empty:
                    meta = dado_topico['V. META'].iloc[0]
                    alcancado = dado_topico['V. ALCANÇADO'].iloc[0]
                    if pd.notna(meta) and pd.notna(alcancado) and meta > 0:
                        atingimento = alcancado / meta
                        percentual = f"{atingimento:.1%}".replace(".", ",")
                        classe_percentual = "percentual-meta-atingida" if atingimento >= 1 else "percentual-abaixo-meta"
                st.markdown(f"<div class='val-box {classe_percentual}'>{percentual}</div>", unsafe_allow_html=True)

        # Coluna 6: Falta
        with col6:
            for t in grupo["topicos"]:
                dado_topico = df_filtrado[df_filtrado['TOPICO'].astype(str).str.strip().str.lower() == t['nome'].strip().lower()]
                
                val_meta = int(dado_topico['V. META'].values[0]) if not dado_topico.empty and 'V. META' in dado_topico and pd.notna(dado_topico['V. META'].values[0]) else 0
                val_alc = int(dado_topico['V. ALCANÇADO'].values[0]) if not dado_topico.empty and 'V. ALCANÇADO' in dado_topico and pd.notna(dado_topico['V. ALCANÇADO'].values[0]) else 0
                
                if not dado_topico.empty and 'FALTA' in dado_topico and pd.notna(dado_topico['FALTA'].values[0]):
                    val_falta = int(dado_topico['FALTA'].values[0])
                else:
                    val_falta = val_meta - val_alc
                    
                classe_falta = ""
                falta_exibida = str(abs(val_falta))
                if not dado_topico.empty:
                    meta = dado_topico['V. META'].iloc[0]
                    alcancado = dado_topico['V. ALCANÇADO'].iloc[0]
                    if pd.notna(meta) and pd.notna(alcancado) and meta > 0:
                        classe_falta = "percentual-meta-atingida" if alcancado >= meta else "percentual-abaixo-meta"
                        if alcancado > meta:
                            falta_exibida = f"+{abs(val_falta)}"
                st.markdown(f"<div class='val-box-falta {classe_falta}'>{falta_exibida}</div>", unsafe_allow_html=True)

# Rodapé
st.markdown("<p class='footer-quote'>\"Eu plantei; Apolo regou; mas Deus deu o crescimento.\" (1 Coríntios 3:6)</p>", unsafe_allow_html=True)
