import json
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="VSE - Vistoria de Serviços Executados",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="expanded",
)

APTO_ITENS = [
  "Drywall - forro wc",
  "Drywall - sanca",
  "Pintura - Preparação",
  "Pintura - 1°demão",
  "Pintura - 2°demão",
  "Pintura - portas",
  "Ceramica - azuleijo",
  "Ceramica - piso",
  "Rejunte - azuleijo",
  "Rejunte - piso",
  "Esquadria de Metalica - janela Q1",
  "Esquadria de Metalica - janela Q2",
  "Esquadria de Metalica - porta balcão",
  "Esquadria de Madeira - porta Q1",
  "Esquadria de Madeira - porta Q2",
  "Esquadria de Madeira - porta Wc",
  "Esquadria de Madeira - porta Ent",
  "Bancadas - pia cozinha",
  "Bancadas - lavatorio",
  "Louças - tanque",
  "Louças - vaso sanitario",
  "Metais - torneiras",
  "Metais - valvulas",
  "Metais - sifao",
  "Metais - canopla e manopla",
  "Eletrica - fiação interna",
  "Eletrica - fiação alimentação",
  "Eletrica - disjuntores  e componentes",
  "Eletrica - modulos e componentes",
  "Eletrica - ventokit",
  "Sistema/Comunicação - interfone",
  "Monocapa Interna - pintura de sacada",
  "Pedras - Pingadeiras",
  "Pedras - Soleiras e Baguete",
  "Testes - água fria",
  "Testes - esgoto",
  "Testes - gás",
  "Testes - elétrico",
  "Limpeza - ralo",
  "Limpeza - grossa",
  "Limpeza - fina"
]

CORREDOR_ITENS = [
  "Iluminação",
  "Lâmpada de emergência",
  "Piso",
  "Rodapé",
  "Pintura",
  "Porta shafts (água, gás, sistema e elétrica)",
  "Placas rota de fuga e identificação bombeiro",
  "Extintores",
  "Mangueiras e metais hidrante",
  "Tampa e acrílico da caixa de hidrante",
  "Tomadas",
  "Vitro hall",
  "Piso tátil no hall"
]

ESCADARIA_ITENS = [
  "Acabamento liso escada",
  "Pintura parede",
  "Pintura piso",
  "Pintura gradil",
  "Pintura corrimão",
  "Iluminação",
  "Lampada de emergência",
  "Corrimão",
  "Gradil",
  "Vitro de ventilação",
  "Porta corta fogo",
  "Piso tatil"
]

LAZER_108_ITENS = [
  "Porta de acesso",
  "Pingadeira",
  "Ponto de torneira",
  "Pintura monocapa",
  "Piso",
  "Rodapé",
  "Grelhas de ralos"
]

LAZER_COBERTO_11_ITENS = [
  "Esquadrias metálicas (janelas e porta balcão acesso à sacada)",
  "Piso",
  "Rodapé",
  "Iluminação e lâmpada de emergência",
  "Pintura",
  "Porta de vidro acesso à área de lazer descoberto lado da frente"
]

LAZER_DESCOBERTO_FRENTE_11_ITENS = [
  "Piso",
  "Rodapé",
  "Pintura monocapa",
  "Pingadeiras",
  "Sanitário 1 - Porta",
  "Sanitário 1 - Piso",
  "Sanitário 1 - Pintura",
  "Sanitário 1 - Lavatório",
  "Sanitário 1 - Vaso sanitário",
  "Sanitário 1 - Vitro",
  "Sanitário 2 - Porta",
  "Sanitário 2 - Piso",
  "Sanitário 2 - Pintura",
  "Sanitário 2 - Lavatório",
  "Sanitário 2 - Vaso sanitário",
  "Sanitário 2 - Vitro"
]

LAZER_DESCOBERTO_CHURRAS_11_ITENS = [
  "Piso",
  "Rodapé",
  "Pintura monocapa",
  "Pingadeiras",
  "Churrasqueira"
]

STATUS_OPTIONS = ["Pendente", "OK", "Não Conforme", "N/A"]


@st.cache_data(show_spinner=False)
def build_base_records():
    floors_units = {
        "1º Andar": [str(u) for u in range(11, 20)],
        "2º Andar": [str(u) for u in range(21, 30)],
        "3º Andar": [str(u) for u in range(31, 40)],
        "4º Andar": [str(u) for u in range(41, 50)],
        "5º Andar": [str(u) for u in range(51, 60)],
        "6º Andar": [str(u) for u in range(61, 70)],
        "7º Andar": [str(u) for u in range(71, 80)],
        "8º Andar": [str(u) for u in range(81, 90)],
        "9º Andar": [str(u) for u in range(91, 100)],
        "10º Andar": [str(u) for u in range(101, 108)] + ["109"],
    }

    rows = []
    floor_order = [f"{i}º Andar" for i in range(1, 12)] + ["Ático"]

    for floor in floor_order:
        if floor in floors_units:
            for u in floors_units[floor]:
                loc = f"Apto {u}"
                for idx, item in enumerate(APTO_ITENS, 1):
                    setor_nome = item.split(" - ")[0] if " - " in item else "Geral"
                    rows.append({
                        "id": f"{floor}|{loc}|{idx:03d}",
                        "Pavimento": floor,
                        "Local": loc,
                        "Tipo": "Apartamento",
                        "Setor": setor_nome,
                        "Item": item,
                        "Status": "Pendente",
                        "Observação": "",
                        "Responsável": "",
                    })

        if floor == "10º Andar":
            loc_108 = "Lazer Descoberto (ex-Apto 108)"
            for idx, item in enumerate(LAZER_108_ITENS, 1):
                rows.append({
                    "id": f"{floor}|{loc_108}|{idx:03d}",
                    "Pavimento": floor,
                    "Local": loc_108,
                    "Tipo": "Área de Lazer",
                    "Setor": "Lazer Descoberto",
                    "Item": item,
                    "Status": "Pendente",
                    "Observação": "",
                    "Responsável": "",
                })

        if floor != "Ático":
            loc_corr = "Corredor"
            for idx, item in enumerate(CORREDOR_ITENS, 1):
                rows.append({
                    "id": f"{floor}|{loc_corr}|{idx:03d}",
                    "Pavimento": floor,
                    "Local": loc_corr,
                    "Tipo": "Corredor",
                    "Setor": "Área Comum",
                    "Item": item,
                    "Status": "Pendente",
                    "Observação": "",
                    "Responsável": "",
                })

        if floor == "11º Andar":
            areas_11 = [
                ("Lazer Coberto", LAZER_COBERTO_11_ITENS),
                ("Lazer Descoberto (Frente)", LAZER_DESCOBERTO_FRENTE_11_ITENS),
                ("Lazer Descoberto (Corredor / Churrasqueira)", LAZER_DESCOBERTO_CHURRAS_11_ITENS),
            ]
            for loc_lazer, itens_lazer in areas_11:
                for idx, item in enumerate(itens_lazer, 1):
                    rows.append({
                        "id": f"{floor}|{loc_lazer}|{idx:03d}",
                        "Pavimento": floor,
                        "Local": loc_lazer,
                        "Tipo": "Área de Lazer",
                        "Setor": loc_lazer,
                        "Item": item,
                        "Status": "Pendente",
                        "Observação": "",
                        "Responsável": "",
                    })

        loc_esc = "Escadaria"
        for idx, item in enumerate(ESCADARIA_ITENS, 1):
            rows.append({
                "id": f"{floor}|{loc_esc}|{idx:03d}",
                "Pavimento": floor,
                "Local": loc_esc,
                "Tipo": "Escadaria",
                "Setor": "Circulação Vertical",
                "Item": item,
                "Status": "Pendente",
                "Observação": "",
                "Responsável": "",
            })

    df = pd.DataFrame(rows)
    return df, floor_order


def init_state():
    if "vse_df" not in st.session_state:
        base_df, floor_order = build_base_records()
        st.session_state.vse_df = base_df
        st.session_state.floor_order = floor_order


def compute_kpis(df: pd.DataFrame):
    total = len(df)
    ok = int((df["Status"] == "OK").sum())
    reprovado = int((df["Status"] == "Não Conforme").sum())
    pendente = int((df["Status"] == "Pendente").sum())
    na = int((df["Status"] == "N/A").sum())
    valid_denom = total - na
    pct = round((ok / valid_denom) * 100, 1) if valid_denom > 0 else 0.0
    return total, ok, reprovado, pendente, na, pct


def main():
    init_state()
    df = st.session_state.vse_df
    floor_order = st.session_state.floor_order

    st.title("🏗️ VSE — Vistoria de Serviços Executados")
    st.caption("Empreendimento Jardins de Mafra • 89 Unidades, Áreas de Lazer, Corredores e Escadarias")

    with st.sidebar:
        st.header("Dados e Backup")
        st.info(
            "Na hospedagem gratuita do Streamlit Community Cloud, alterações ficam na sessão ativa. "
            "Exporte o CSV ou JSON ao final do dia para guardar seu histórico."
        )

        uploaded = st.file_uploader("Importar backup (.csv ou .json)", type=["csv", "json"])
        if uploaded is not None:
            try:
                if uploaded.name.endswith(".csv"):
                    imp_df = pd.read_csv(uploaded, dtype=str).fillna("")
                else:
                    imp_df = pd.DataFrame(json.load(uploaded)).fillna("")
                required_cols = {"id", "Status", "Observação", "Responsável"}
                if required_cols.issubset(set(imp_df.columns)):
                    merged = df.set_index("id")
                    imp_idx = imp_df.set_index("id")
                    common_ids = merged.index.intersection(imp_idx.index)
                    for col in ["Status", "Observação", "Responsável"]:
                        if col in imp_idx.columns:
                            merged.loc[common_ids, col] = imp_idx.loc[common_ids, col]
                    merged.loc[~merged["Status"].isin(STATUS_OPTIONS), "Status"] = "Pendente"
                    st.session_state.vse_df = merged.reset_index()
                    st.success(f"{len(common_ids)} registros importados com sucesso!")
                    df = st.session_state.vse_df
                else:
                    st.error("Arquivo inválido: colunas obrigatórias ausentes.")
            except Exception as e:
                st.error(f"Erro ao importar arquivo: {e}")

        csv_bytes = df.drop(columns=["id"]).to_csv(index=False).encode("utf-8-sig")
        st.download_button(
            label="⬇️ Baixar Backup CSV",
            data=csv_bytes,
            file_name="vse_jardins_de_mafra.csv",
            mime="text/csv",
            use_container_width=True,
        )

        json_bytes = df.to_json(orient="records", force_ascii=False, indent=2).encode("utf-8")
        st.download_button(
            label="⬇️ Baixar Backup JSON",
            data=json_bytes,
            file_name="vse_jardins_de_mafra.json",
            mime="application/json",
            use_container_width=True,
        )

        if st.button("🔄 Resetar Todos os Status para Pendente", use_container_width=True):
            reset_df, _ = build_base_records()
            st.session_state.vse_df = reset_df
            st.rerun()

    g_total, g_ok, g_rep, g_pend, g_na, g_pct = compute_kpis(df)
    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Total de Itens", g_total)
    c2.metric("Aprovados (OK)", g_ok)
    c3.metric("Não Conforme", g_rep)
    c4.metric("Pendentes", g_pend)
    c5.metric("Avanço Geral", f"{g_pct}%")

    tab1, tab2, tab3 = st.tabs([
        "📋 Vistoria por Local",
        "🏢 Resumo por Pavimento",
        "🔎 Consulta Geral / Filtros",
    ])

    with tab1:
        col_f1, col_f2, col_f3 = st.columns([1.2, 1.5, 1.3])
        with col_f1:
            pav_sel = st.selectbox("Pavimento", options=floor_order, index=0, key="tab1_pav")

        locais_do_pav = (
            df[df["Pavimento"] == pav_sel]["Local"]
            .drop_duplicates()
            .tolist()
        )
        with col_f2:
            loc_sel = st.selectbox("Local / Unidade", options=locais_do_pav, index=0, key="tab1_loc")

        with col_f3:
            status_filter = st.multiselect(
                "Filtrar por Status",
                options=STATUS_OPTIONS,
                default=STATUS_OPTIONS,
                key="tab1_status_filter",
            )

        mask_loc = (df["Pavimento"] == pav_sel) & (df["Local"] == loc_sel)
        loc_df = df[mask_loc].copy()
        l_total, l_ok, l_rep, l_pend, l_na, l_pct = compute_kpis(loc_df)

        st.markdown(f"### {pav_sel} — {loc_sel}")
        k1, k2, k3, k4 = st.columns(4)
        k1.metric("Itens do Local", l_total)
        k2.metric("OK", l_ok)
        k3.metric("Não Conforme", l_rep)
        k4.metric("Concluído", f"{l_pct}%")

        view_df = loc_df[loc_df["Status"].isin(status_filter)] if status_filter else loc_df.iloc[0:0]

        edited_view = st.data_editor(
            view_df[["id", "Setor", "Item", "Status", "Observação", "Responsável"]],
            column_config={
                "id": None,
                "Setor": st.column_config.TextColumn("Setor", disabled=True, width="medium"),
                "Item": st.column_config.TextColumn("Etapa / Serviço", disabled=True, width="large"),
                "Status": st.column_config.SelectboxColumn(
                    "Status",
                    options=STATUS_OPTIONS,
                    required=True,
                    width="medium",
                ),
                "Observação": st.column_config.TextColumn("Observação", width="large"),
                "Responsável": st.column_config.TextColumn("Responsável", width="medium"),
            },
            hide_index=True,
            use_container_width=True,
            key=f"editor_{pav_sel}_{loc_sel}",
        )

        if st.button("💾 Salvar Alterações deste Local", type="primary", key="btn_save_local"):
            updated_df = st.session_state.vse_df.set_index("id")
            for _, row in edited_view.iterrows():
                rid = row["id"]
                if rid in updated_df.index:
                    updated_df.loc[rid, "Status"] = row["Status"]
                    updated_df.loc[rid, "Observação"] = row["Observação"]
                    updated_df.loc[rid, "Responsável"] = row["Responsável"]
            st.session_state.vse_df = updated_df.reset_index()
            st.success(f"Vistoria de {loc_sel} ({pav_sel}) salva com sucesso!")
            st.rerun()

    with tab2:
        pav_resumo = st.selectbox(
            "Selecione o Pavimento para Resumo",
            options=["Todos os Pavimentos"] + floor_order,
            index=0,
            key="tab2_pav",
        )

        sub_df = df if pav_resumo == "Todos os Pavimentos" else df[df["Pavimento"] == pav_resumo]

        resumo_rows = []
        for (pav, loc, tipo), grp in sub_df.groupby(["Pavimento", "Local", "Tipo"], sort=False):
            t, ok, rep, pend, na, pct = compute_kpis(grp)
            resumo_rows.append({
                "Pavimento": pav,
                "Local": loc,
                "Tipo": tipo,
                "Total": t,
                "OK": ok,
                "Não Conforme": rep,
                "Pendente": pend,
                "N/A": na,
                "% Concluído": pct,
            })

        resumo_df = pd.DataFrame(resumo_rows)
        st.dataframe(resumo_df, use_container_width=True, hide_index=True)

        st.subheader("Consolidado por Pavimento")
        pav_rows = []
        for pav in floor_order:
            p_grp = df[df["Pavimento"] == pav]
            t, ok, rep, pend, na, pct = compute_kpis(p_grp)
            pav_rows.append({
                "Pavimento": pav,
                "Total de Itens": t,
                "OK": ok,
                "Não Conforme": rep,
                "Pendente": pend,
                "% Concluído": pct,
            })
        st.dataframe(pd.DataFrame(pav_rows), use_container_width=True, hide_index=True)

    with tab3:
        fc1, fc2, fc3 = st.columns(3)
        with fc1:
            f_pav = st.multiselect("Pavimentos", options=floor_order, default=[], key="tab3_pav")
        with fc2:
            f_tipo = st.multiselect(
                "Tipo de Local",
                options=df["Tipo"].unique().tolist(),
                default=[],
                key="tab3_tipo",
            )
        with fc3:
            f_status = st.multiselect(
                "Status",
                options=STATUS_OPTIONS,
                default=[],
                key="tab3_status",
            )

        q_df = df.copy()
        if f_pav:
            q_df = q_df[q_df["Pavimento"].isin(f_pav)]
        if f_tipo:
            q_df = q_df[q_df["Tipo"].isin(f_tipo)]
        if f_status:
            q_df = q_df[q_df["Status"].isin(f_status)]

        st.write(f"Exibindo **{len(q_df)}** registros:")
        st.dataframe(
            q_df.drop(columns=["id"]),
            use_container_width=True,
            hide_index=True,
        )


if __name__ == "__main__":
    main()
