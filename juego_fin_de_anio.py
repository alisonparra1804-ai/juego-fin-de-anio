import streamlit as st

st.set_page_config(page_title="100 personas dijeron", page_icon="🎉", layout="wide")

RONDAS = [
    ("Algo que se hace a las 12 de la noche",
     "Abrazarse:35|Quemar el año viejo:30|Comer las uvas:20|Correr con la maleta:10|Pedir deseos:5"),
    ("Un propósito que casi nadie cumple",
     "Hacer ejercicio:38|Ahorrar:27|Bajar de peso:20|Estudiar más:10|Dormir temprano:5"),
    ("Un color de ropa interior para la suerte", "Amarillo:60|Rojo:35|Verde:5"),
    ("Una cábala de fin de año",
     "Las 12 uvas:40|La maleta:28|Ropa interior de color:18|Dinero en el bolsillo o zapato:9|Comer lentejas:5"),
    ("Algo que se necesita para armar un año viejo",
     "Ropa vieja:40|Aserrín o papel:30|Careta:20|Zapatos:7|Testamento:3"),
    ("A quién representan los monigotes",
     "Políticos:45|Futbolistas:22|Personajes de TV o películas:18|Un familiar:10|El jefe o profesor:5"),
    ("Algo que se ve en la calle el 31 de diciembre",
     "Viudas:42|Años viejos:33|Fuegos artificiales:13|Gente comprando apurada:8|Personas corriendo con maletas:4"),
    ("Algo que se le pide al año nuevo (vale doble)",
     "Salud:39|Dinero:31|Trabajo:15|Amor:10|Viajes:5"),
]

s = st.session_state
for clave, valor in {"n": 0, "pozo": 0, "x": 0, "p": [0, 0], "vistas": set(), "dadas": set()}.items():
    s.setdefault(clave, valor)


def destapar(i, puntos):
    s.vistas.add((s.n, i))
    if s.n not in s.dadas:
        s.pozo += puntos * (2 if s.n == len(RONDAS) - 1 else 1)


def dar(equipo):
    if s.pozo:
        s.p[equipo] += s.pozo
        s.pozo = 0
        s.dadas.add(s.n)


def error():
    s.x = s.x % 3 + 1


def mover(paso):
    s.n += paso
    s.pozo = s.x = 0
    if s.n not in s.dadas:
        s.vistas = {v for v in s.vistas if v[0] != s.n}


pregunta, respuestas = RONDAS[s.n]
st.title("🎉 100 personas dijeron")
st.header(f"Ronda {s.n + 1} de {len(RONDAS)}: {pregunta}")

for i, item in enumerate(respuestas.split("|")):
    texto, puntos = item.rsplit(":", 1)
    visible = (s.n, i) in s.vistas
    st.button(f"{texto}  ·  {puntos}" if visible else f"{i + 1}  ·  ❓",
              key=f"r{s.n}_{i}", on_click=destapar, args=(i, int(puntos)),
              disabled=visible, use_container_width=True)

st.subheader("❌ " * s.x if s.x else " ")

c1, c2, c3 = st.columns(3)
for col, e in ((c1, 0), (c3, 1)):
    nombre = col.text_input(f"Nombre del equipo {e + 1}", f"Equipo {e + 1}")
    col.metric(nombre, s.p[e])
    col.button("Dar puntos", key=f"dar{e}", on_click=dar, args=(e,))
c2.metric("En juego", s.pozo)
c2.button("Marcar X", on_click=error)

a, b = st.columns(2)
a.button("Ronda anterior", on_click=mover, args=(-1,), disabled=s.n == 0)
b.button("Siguiente ronda", on_click=mover, args=(1,), disabled=s.n == len(RONDAS) - 1)
