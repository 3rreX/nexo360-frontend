import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Nexo360 | Panel terapéutico",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

datos_demo = [
    {
        "id": 1,
        "fecha": "25-06-2026 09:30",
        "codigo_usuario": "TK-001",
        "nombre_profesional": "Terapeuta 01",
        "tipo_mensaje": "Audio",
        "tipo_intervencion": "Intervención espontánea",
        "texto_o_caption": "",
        "transcripcion_audio": (
            "La persona usuaria manifiesta ansiedad y deseos de consumo "
            "luego de una discusión familiar. Se acuerda realizar "
            "seguimiento durante la tarde."
        ),
        "ruta_archivo": "",
        "nivel_urgencia": "Media",
        "estado": "Pendiente",
        "observacion_revision": "",
        "revisado_por": "",
    },
    {
        "id": 2,
        "fecha": "25-06-2026 10:15",
        "codigo_usuario": "TK-004",
        "nombre_profesional": "Terapeuta 02",
        "tipo_mensaje": "Texto",
        "tipo_intervencion": "Seguimiento",
        "texto_o_caption": (
            "Se revisó el cumplimiento del acuerdo anterior. "
            "La persona informa que asistió al taller programado."
        ),
        "transcripcion_audio": "",
        "ruta_archivo": "",
        "nivel_urgencia": "Normal",
        "estado": "Validado",
        "observacion_revision": "Registro revisado y confirmado.",
        "revisado_por": "Coordinador Demo",
    },
    {
        "id": 3,
        "fecha": "25-06-2026 11:40",
        "codigo_usuario": "TK-002",
        "nombre_profesional": "Terapeuta 03",
        "tipo_mensaje": "Imagen",
        "tipo_intervencion": "Actividad grupal",
        "texto_o_caption": (
            "Fotografía ficticia correspondiente a una actividad grupal."
        ),
        "transcripcion_audio": "",
        "ruta_archivo": "",
        "nivel_urgencia": "Normal",
        "estado": "Borrador",
        "observacion_revision": "",
        "revisado_por": "",
    },
    {
        "id": 4,
        "fecha": "25-06-2026 12:20",
        "codigo_usuario": "TK-003",
        "nombre_profesional": "Terapeuta 01",
        "tipo_mensaje": "Audio",
        "tipo_intervencion": "Alerta",
        "texto_o_caption": "",
        "transcripcion_audio": (
            "La persona usuaria manifiesta intención de abandonar "
            "el programa y presenta una elevada alteración emocional."
        ),
        "ruta_archivo": "",
        "nivel_urgencia": "Alta",
        "estado": "Pendiente",
        "observacion_revision": "",
        "revisado_por": "",
    },
    {
        "id": 5,
        "fecha": "25-06-2026 14:05",
        "codigo_usuario": "TK-005",
        "nombre_profesional": "Terapeuta 02",
        "tipo_mensaje": "Texto",
        "tipo_intervencion": "Intervención programada",
        "texto_o_caption": (
            "La persona participa activamente y reconoce avances "
            "en el cumplimiento de sus objetivos semanales."
        ),
        "transcripcion_audio": "",
        "ruta_archivo": "",
        "nivel_urgencia": "Baja",
        "estado": "Validado",
        "observacion_revision": (
            "No se identifican observaciones adicionales."
        ),
        "revisado_por": "Coordinador Demo",
    },
    {
        "id": 6,
        "fecha": "25-06-2026 15:10",
        "codigo_usuario": "TK-006",
        "nombre_profesional": "Terapeuta 03",
        "tipo_mensaje": "Audio",
        "tipo_intervencion": "Alerta",
        "texto_o_caption": "",
        "transcripcion_audio": (
            "La persona usuaria presenta una crisis emocional y solicita "
            "atención inmediata del equipo terapéutico."
        ),
        "ruta_archivo": "",
        "nivel_urgencia": "Crítica",
        "estado": "Pendiente",
        "observacion_revision": "",
        "revisado_por": "",
    },
]

df_inicial = pd.DataFrame(datos_demo)

if "registros" not in st.session_state:
    st.session_state.registros = df_inicial.copy()

df = st.session_state.registros

st.markdown(
    """
    <style>
        :root {
            --navy: #102A43;
            --blue: #1F5EFF;
            --blue-soft: #EAF0FF;
            --green: #2E7D32;
            --yellow: #F9A825;
            --red: #C62828;
            --border: #E4EAF1;
            --muted: #6B778C;
            --surface: #FFFFFF;
            --surface-soft: #F7F9FC;
        }

        .stApp {
            background: var(--surface-soft);
        }

        .block-container {
            padding-top: 1.5rem;
            padding-bottom: 2rem;
            max-width: 1450px;
        }

        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #102A43 0%, #163B63 100%);
            border-right: 1px solid rgba(255,255,255,0.08);
        }

        [data-testid="stSidebar"] * {
            color: white;
        }

        [data-testid="stSidebar"] .stRadio label {
            padding: 0.55rem 0.65rem;
            border-radius: 10px;
        }

        [data-testid="stSidebar"] .stRadio label:hover {
            background: rgba(255,255,255,0.08);
        }

        [data-testid="stMetric"] {
            background: var(--surface);
            border: 1px solid var(--border);
            padding: 18px;
            border-radius: 16px;
            box-shadow: 0 8px 24px rgba(16, 42, 67, 0.06);
        }

        [data-testid="stMetricLabel"] {
            color: var(--muted);
        }

        .app-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 16px;
            background: linear-gradient(135deg, #FFFFFF 0%, #F2F6FF 100%);
            border: 1px solid var(--border);
            border-radius: 18px;
            padding: 22px 24px;
            margin-bottom: 20px;
            box-shadow: 0 8px 24px rgba(16, 42, 67, 0.05);
        }

        .app-title {
            font-size: 2rem;
            font-weight: 800;
            color: var(--navy);
            margin: 0;
            line-height: 1.1;
        }

        .app-subtitle {
            color: var(--muted);
            margin: 6px 0 0 0;
            font-size: 0.98rem;
        }

        .status-pill {
            display: inline-block;
            padding: 7px 12px;
            border-radius: 999px;
            font-size: 0.82rem;
            font-weight: 700;
            background: var(--blue-soft);
            color: var(--blue);
            border: 1px solid #CFD9FF;
            white-space: nowrap;
        }

        .tarjeta-alerta {
            border: 1px solid var(--border);
            border-radius: 14px;
            padding: 18px;
            margin-bottom: 12px;
            background: var(--surface);
            box-shadow: 0 6px 18px rgba(16, 42, 67, 0.05);
        }

        .urgencia-critica { border-left: 7px solid var(--red); }
        .urgencia-alta { border-left: 7px solid #E53935; }
        .urgencia-media { border-left: 7px solid var(--yellow); }

        .badge {
            display: inline-block;
            border-radius: 999px;
            padding: 4px 9px;
            font-size: 0.78rem;
            font-weight: 700;
            margin-left: 6px;
        }

        .badge-validado { background: #E8F5E9; color: var(--green); }
        .badge-pendiente { background: #FFF8E1; color: #A66A00; }
        .badge-borrador { background: #ECEFF1; color: #455A64; }
        .badge-observado { background: #FFF3E0; color: #EF6C00; }
        .badge-descartado { background: #FFEBEE; color: var(--red); }

        .stButton > button,
        .stDownloadButton > button,
        [data-testid="stFormSubmitButton"] > button {
            border-radius: 10px;
            font-weight: 700;
            border: 1px solid #B9C7D8;
        }

        [data-testid="stDataFrame"] {
            background: white;
            border: 1px solid var(--border);
            border-radius: 14px;
            overflow: hidden;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


def render_header(title: str, subtitle: str, pill: str = "Prototipo funcional"):
    st.markdown(
        f"""
        <div class="app-header">
            <div>
                <h1 class="app-title">{title}</h1>
                <p class="app-subtitle">{subtitle}</p>
            </div>
            <span class="status-pill">{pill}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

with st.sidebar:
    st.title("🧠 Nexo360")
    st.caption("Panel de análisis terapéutico")
    st.divider()

    pagina = st.radio(
        "Navegación",
        ["Resumen", "Registros", "Revisión", "Alertas"],
    )

    st.divider()
    st.write("**Sesión activa**")
    st.write("👤 analista.demo")
    st.caption("Entorno de demostración")

if pagina == "Resumen":
    render_header(
        "Resumen general",
        "Indicadores operativos y actividad reciente del sistema.",
        "Vista ejecutiva",
    )

    total_registros = len(df)
    pendientes = len(df[df["estado"].isin(["Pendiente", "Borrador"])])
    alertas = len(df[df["nivel_urgencia"].isin(["Alta", "Crítica"])])
    audios = len(df[df["tipo_mensaje"] == "Audio"])

    columna1, columna2, columna3, columna4 = st.columns(4)

    with columna1:
        st.metric("Registros totales", total_registros)
    with columna2:
        st.metric("Pendientes de revisión", pendientes)
    with columna3:
        st.metric("Alertas prioritarias", alertas)
    with columna4:
        st.metric("Audios transcritos", audios)

    st.divider()
    grafico1, grafico2 = st.columns(2)

    with grafico1:
        st.subheader("Registros por tipo")
        datos_tipo = (
            df["tipo_mensaje"]
            .value_counts()
            .rename_axis("Tipo")
            .reset_index(name="Cantidad")
        )
        st.bar_chart(datos_tipo, x="Tipo", y="Cantidad")

    with grafico2:
        st.subheader("Registros por estado")
        datos_estado = (
            df["estado"]
            .value_counts()
            .rename_axis("Estado")
            .reset_index(name="Cantidad")
        )
        st.bar_chart(datos_estado, x="Estado", y="Cantidad")

    st.divider()
    st.subheader("Actividad reciente")

    columnas_resumen = [
        "id",
        "fecha",
        "codigo_usuario",
        "nombre_profesional",
        "tipo_mensaje",
        "tipo_intervencion",
        "nivel_urgencia",
        "estado",
    ]

    st.dataframe(
        df[columnas_resumen],
        use_container_width=True,
        hide_index=True,
    )

elif pagina == "Registros":
    render_header(
        "Explorador de registros",
        "Filtre, busque y consulte intervenciones registradas.",
        "Consulta avanzada",
    )

    filtro1, filtro2, filtro3, filtro4 = st.columns(4)

    with filtro1:
        tipo_seleccionado = st.selectbox(
            "Tipo de contenido",
            ["Todos", "Audio", "Texto", "Imagen"],
        )

    with filtro2:
        estado_seleccionado = st.selectbox(
            "Estado",
            [
                "Todos",
                "Borrador",
                "Pendiente",
                "Validado",
                "Observado",
                "Descartado",
            ],
        )

    with filtro3:
        urgencia_seleccionada = st.selectbox(
            "Urgencia",
            ["Todas", "Normal", "Baja", "Media", "Alta", "Crítica"],
        )

    with filtro4:
        profesionales = ["Todos"] + sorted(
            df["nombre_profesional"].dropna().unique().tolist()
        )
        profesional_seleccionado = st.selectbox(
            "Profesional",
            profesionales,
        )

    busqueda = st.text_input(
        "Buscar registro",
        placeholder="Código de usuario, profesional, texto o transcripción...",
    )

    datos_filtrados = df.copy()

    if tipo_seleccionado != "Todos":
        datos_filtrados = datos_filtrados[
            datos_filtrados["tipo_mensaje"] == tipo_seleccionado
        ]

    if estado_seleccionado != "Todos":
        datos_filtrados = datos_filtrados[
            datos_filtrados["estado"] == estado_seleccionado
        ]

    if urgencia_seleccionada != "Todas":
        datos_filtrados = datos_filtrados[
            datos_filtrados["nivel_urgencia"] == urgencia_seleccionada
        ]

    if profesional_seleccionado != "Todos":
        datos_filtrados = datos_filtrados[
            datos_filtrados["nombre_profesional"] == profesional_seleccionado
        ]

    if busqueda:
        termino = busqueda.lower().strip()

        mascara = (
            datos_filtrados["codigo_usuario"]
            .fillna("")
            .str.lower()
            .str.contains(termino, regex=False)
            |
            datos_filtrados["nombre_profesional"]
            .fillna("")
            .str.lower()
            .str.contains(termino, regex=False)
            |
            datos_filtrados["texto_o_caption"]
            .fillna("")
            .str.lower()
            .str.contains(termino, regex=False)
            |
            datos_filtrados["transcripcion_audio"]
            .fillna("")
            .str.lower()
            .str.contains(termino, regex=False)
        )

        datos_filtrados = datos_filtrados[mascara]

    st.write(f"Resultados encontrados: **{len(datos_filtrados)}**")

    columnas_tabla = [
        "id",
        "fecha",
        "codigo_usuario",
        "nombre_profesional",
        "tipo_mensaje",
        "tipo_intervencion",
        "nivel_urgencia",
        "estado",
    ]

    st.dataframe(
        datos_filtrados[columnas_tabla],
        use_container_width=True,
        hide_index=True,
    )

    archivo_csv = datos_filtrados.to_csv(index=False).encode("utf-8-sig")

    st.download_button(
        label="Exportar resultados a CSV",
        data=archivo_csv,
        file_name="registros_nexo360.csv",
        mime="text/csv",
    )

elif pagina == "Revisión":
    render_header(
        "Revisión de registros",
        "Analice, clasifique y valide cada intervención.",
        "Validación profesional",
    )

    identificadores = df["id"].tolist()

    id_seleccionado = st.selectbox(
        "Seleccione un registro",
        identificadores,
        format_func=lambda identificador: (
            f"Registro #{identificador} - "
            f"{df.loc[df['id'] == identificador, 'codigo_usuario'].iloc[0]}"
        ),
    )

    indice = df[df["id"] == id_seleccionado].index[0]
    registro = df.loc[indice]

    columna_detalle, columna_revision = st.columns([2, 1])

    with columna_detalle:
        st.subheader(f"Registro #{registro['id']}")

        informacion1, informacion2, informacion3 = st.columns(3)

        with informacion1:
            st.write("**Persona usuaria**")
            st.write(registro["codigo_usuario"])

        with informacion2:
            st.write("**Profesional**")
            st.write(registro["nombre_profesional"])

        with informacion3:
            st.write("**Fecha**")
            st.write(registro["fecha"])

        st.divider()
        st.write(f"**Tipo de intervención:** {registro['tipo_intervencion']}")
        st.write(f"**Tipo de contenido:** {registro['tipo_mensaje']}")
        st.write(f"**Nivel de urgencia actual:** {registro['nivel_urgencia']}")
        estado_clase = {
            "Validado": "badge-validado",
            "Pendiente": "badge-pendiente",
            "Borrador": "badge-borrador",
            "Observado": "badge-observado",
            "Descartado": "badge-descartado",
        }.get(registro["estado"], "badge-borrador")

        st.markdown(
            f"**Estado actual:** "
            f"<span class='badge {estado_clase}'>{registro['estado']}</span>",
            unsafe_allow_html=True,
        )

        if registro["texto_o_caption"]:
            st.subheader("Texto o descripción")
            st.info(registro["texto_o_caption"])

        if registro["transcripcion_audio"]:
            st.subheader("Transcripción automática")
            st.text_area(
                "Contenido transcrito",
                value=registro["transcripcion_audio"],
                height=180,
                disabled=True,
            )

        if registro["tipo_mensaje"] == "Audio":
            st.subheader("Audio asociado")

            if registro["ruta_archivo"]:
                try:
                    st.audio(registro["ruta_archivo"])
                except Exception:
                    st.warning("No fue posible cargar el archivo de audio.")
            else:
                st.warning(
                    "El reproductor aparecerá aquí cuando el backend "
                    "entregue la ruta del archivo."
                )

        elif registro["tipo_mensaje"] == "Imagen":
            st.subheader("Imagen asociada")

            if registro["ruta_archivo"]:
                try:
                    st.image(
                        registro["ruta_archivo"],
                        use_container_width=True,
                    )
                except Exception:
                    st.warning("No fue posible cargar la imagen.")
            else:
                st.warning(
                    "La imagen aparecerá aquí cuando el backend "
                    "entregue la ruta del archivo."
                )

    with columna_revision:
        st.subheader("Validación")

        estados = [
            "Borrador",
            "Pendiente",
            "Validado",
            "Observado",
            "Descartado",
        ]

        urgencias = [
            "Normal",
            "Baja",
            "Media",
            "Alta",
            "Crítica",
        ]

        indice_estado = (
            estados.index(registro["estado"])
            if registro["estado"] in estados
            else 0
        )

        indice_urgencia = (
            urgencias.index(registro["nivel_urgencia"])
            if registro["nivel_urgencia"] in urgencias
            else 0
        )

        with st.form(key=f"formulario_revision_{id_seleccionado}"):
            nuevo_estado = st.selectbox(
                "Estado",
                estados,
                index=indice_estado,
            )

            nueva_urgencia = st.selectbox(
                "Nivel de urgencia",
                urgencias,
                index=indice_urgencia,
            )

            observacion = st.text_area(
                "Observación del analista",
                value=registro["observacion_revision"],
                placeholder="Ingrese observaciones, correcciones o acuerdos...",
                height=150,
            )

            revisor = st.text_input(
                "Revisado por",
                value=(
                    registro["revisado_por"]
                    if registro["revisado_por"]
                    else "analista.demo"
                ),
            )

            guardar = st.form_submit_button(
                "Guardar revisión",
                use_container_width=True,
            )

        if guardar:
            st.session_state.registros.loc[indice, "estado"] = nuevo_estado
            st.session_state.registros.loc[
                indice, "nivel_urgencia"
            ] = nueva_urgencia
            st.session_state.registros.loc[
                indice, "observacion_revision"
            ] = observacion
            st.session_state.registros.loc[
                indice, "revisado_por"
            ] = revisor

            st.success("La revisión fue guardada correctamente.")
            st.rerun()

        st.divider()
        st.write("**Información de revisión**")
        st.write(
            f"Revisado por: {registro['revisado_por'] or 'Sin revisión'}"
        )
        st.write(
            f"Observación: {registro['observacion_revision'] or 'Sin observaciones'}"
        )

elif pagina == "Alertas":
    render_header(
        "Alertas y prioridades",
        "Registros que requieren atención preferente.",
        "Monitoreo prioritario",
    )

    datos_alertas = df[
        df["nivel_urgencia"].isin(["Media", "Alta", "Crítica"])
    ].copy()

    total_alertas = len(datos_alertas)
    alertas_altas = len(
        datos_alertas[datos_alertas["nivel_urgencia"] == "Alta"]
    )
    alertas_criticas = len(
        datos_alertas[datos_alertas["nivel_urgencia"] == "Crítica"]
    )

    indicador1, indicador2, indicador3 = st.columns(3)

    with indicador1:
        st.metric("Total de alertas", total_alertas)

    with indicador2:
        st.metric("Urgencia alta", alertas_altas)

    with indicador3:
        st.metric("Urgencia crítica", alertas_criticas)

    st.divider()

    if datos_alertas.empty:
        st.success("No existen alertas prioritarias.")

    else:
        orden_urgencias = {
            "Crítica": 1,
            "Alta": 2,
            "Media": 3,
        }

        datos_alertas["orden"] = datos_alertas["nivel_urgencia"].map(
            orden_urgencias
        )

        datos_alertas = datos_alertas.sort_values(by=["orden", "id"])

        for _, alerta in datos_alertas.iterrows():
            if alerta["nivel_urgencia"] == "Crítica":
                clase = "urgencia-critica"
            elif alerta["nivel_urgencia"] == "Alta":
                clase = "urgencia-alta"
            else:
                clase = "urgencia-media"

            contenido = (
                alerta["transcripcion_audio"]
                or alerta["texto_o_caption"]
                or "Sin descripción disponible."
            )

            if len(contenido) > 180:
                contenido = contenido[:180] + "..."

            st.markdown(
                f"""
                <div class="tarjeta-alerta {clase}">
                    <h4>
                        {alerta['codigo_usuario']}
                        — Urgencia {alerta['nivel_urgencia']}
                    </h4>
                    <p><strong>Profesional:</strong> {alerta['nombre_profesional']}</p>
                    <p><strong>Tipo de intervención:</strong> {alerta['tipo_intervencion']}</p>
                    <p><strong>Fecha:</strong> {alerta['fecha']}</p>
                    <p><strong>Estado:</strong> {alerta['estado']}</p>
                    <p><strong>Resumen:</strong><br>{contenido}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.subheader("Tabla de alertas")

        columnas_alertas = [
            "id",
            "fecha",
            "codigo_usuario",
            "nombre_profesional",
            "tipo_intervencion",
            "nivel_urgencia",
            "estado",
        ]

        st.dataframe(
            datos_alertas[columnas_alertas],
            use_container_width=True,
            hide_index=True,
        )
