# elecciones_chile_streamlit.py
# App informativa con datos reales sobre las elecciones en Chile 2025

import streamlit as st

st.set_page_config(page_title="Elecciones en Chile 2025", page_icon="🇨🇱", layout="centered")

st.title("🇨🇱 Elecciones en Chile 2025")
st.subheader("Datos Generales — Fuentes Oficiales y Medios Verificados")

st.markdown("""
### 🗓️ Fecha de las elecciones generales
**16 de noviembre de 2025**  
Ese día se elegirá **Presidente de la República**, **diputados** y **senadores**.  
Si ningún candidato obtiene más del 50 % de los votos válidos, habrá **segunda vuelta** el **14 de diciembre de 2025**.  
Fuente: [Wikipedia - Elección presidencial de Chile 2025](https://es.wikipedia.org/wiki/Elecci%C3%B3n_presidencial_de_Chile_de_2025)
""")

st.divider()

st.markdown("""
### 🗳️ Sistema electoral
- El voto es **obligatorio** desde la reforma constitucional de 2023.  
- La **inscripción es automática** para los ciudadanos chilenos.  
- Se elige presidente en **dos vueltas** si es necesario.  
- En esta elección también se renovará **toda la Cámara de Diputadas y Diputados** y la **mitad del Senado**.  
Fuente: [SERVEL](https://www.servel.cl)
""")

st.divider()

st.markdown("""
### 🧾 Primarias presidenciales 2025
- **Fecha:** 29 de junio de 2025  
- **Coalición participante:** Unidad por Chile  
- **Resultados (93,7 % escrutado):**
    - Jeannette Jara — 60.1 %  
    - Carolina Tohá — 27.7 %  
    - Gonzalo Winter — 9.0 %  
    - Jaime Mulet — 2.7 %  
Fuente: [SERVEL - Resultados Oficiales 2025](https://www.servel.cl)
""")

st.divider()

st.markdown("""
### 👩‍💼 Candidaturas presidenciales confirmadas (hasta octubre 2025)
- **Jeannette Jara** — Unidad por Chile  
- **Evelyn Matthei** — Chile Vamos  
- **Franco Parisi** — Partido de la Gente  
- **José Antonio Kast** — Republicanos  
*(Fuentes: [BBC News](https://www.bbc.com/mundo), [El País](https://elpais.com/chile))*
""")

st.divider()

st.markdown("""
### ⚖️ Condiciones legales
- El **sufragio es obligatorio** bajo pena de multa (entre 0.5 y 3 UTM ≈ 35,000–210,000 CLP).  
- Los **candidatos independientes** deben reunir más de 35,000 patrocinios válidos para postular.  
- Los **extranjeros** residentes legales por más de 5 años también pueden votar.  
Fuente: [Servicio Electoral de Chile (SERVEL)](https://www.servel.cl)
""")

st.divider()

st.markdown("""
### 📰 Contexto reciente
- Chile llega a estas elecciones tras un ciclo de reformas constitucionales y económicas.  
- La discusión pública gira en torno a temas de seguridad, pensiones y crecimiento.  
- La participación ciudadana ha ido en aumento desde el retorno del voto obligatorio en 2023.  
Fuente: [Reuters](https://www.reuters.com/world/americas/chile-election-2025/)
""")

st.caption("App informativa basada en fuentes oficiales (SERVEL, Wikipedia, BBC, El País, Reuters) — Actualizado a octubre de 2025.")
