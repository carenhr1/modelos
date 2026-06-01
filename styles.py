# styles.py

def load_css():
   
    return """
<style>
:root {
    --blue: #2563eb; --purple: #7c3aed;
    --gray-50: #f9fafb; --gray-100: #f3f4f6; --gray-200: #e5e7eb;
    --gray-500: #6b7280; --gray-700: #374151; --gray-900: #111827;
    --blue-50: #eff6ff; --blue-900: #1e40af;
    --purple-50: #f5f3ff; --purple-900: #5b21b6;
}

.stApp { background: #fff; color: var(--gray-900); }
[data-testid="stSidebar"], #MainMenu, footer, header { display: none; visibility: hidden; }

p, span, label, div { color: var(--gray-900); }
.stMarkdown p, [data-testid="stNumberInput"] label,
.stRadio label, .stSelectbox label { color: var(--gray-700) !important; }
[data-testid="stNumberInput"] label { font-weight: 600; }
.stCaption { color: var(--gray-500) !important; }
[data-testid="stDataEditor"] { border-radius: 12px; border: 1px solid var(--gray-200); overflow: hidden; }
hr { border-color: var(--gray-200) !important; }

/* Títulos */
.main-title { text-align: center; font-size: 2.4rem; font-weight: 800; color: var(--gray-900); margin-bottom: .2rem; }
.subtitle   { text-align: center; color: var(--gray-500); font-size: 1rem; margin-bottom: 1.5rem; }

/* Secciones */
.section-header, .section-header-purple {
    padding: .5rem 1rem; border-radius: 0 8px 8px 0;
    font-size: 1rem; font-weight: 700; margin: 1.5rem 0 1rem;
}
.section-header        { border-left: 4px solid var(--blue);   background: var(--blue-50);   color: var(--blue-900); }
.section-header-purple { border-left: 4px solid var(--purple); background: var(--purple-50); color: var(--purple-900); }

/* Tarjetas métricas */
.metric-card  { background: var(--gray-50); border: 1px solid var(--gray-200); border-radius: 14px; padding: 1rem 1.2rem; text-align: center; }
.metric-label { color: var(--gray-500); font-size: .78rem; text-transform: uppercase; letter-spacing: 1px; margin-bottom: .3rem; }
.metric-value         { color: var(--gray-900); font-size: 1.8rem; font-weight: 700; }
.metric-value.green   { color: #059669; }
.metric-value.red     { color: #dc2626; }
.metric-value.blue    { color: var(--blue); }
.metric-value.purple  { color: var(--purple); }

/* Balance */
.balance-ok, .balance-err { border-radius: 10px; padding: .5rem 1rem; text-align: center; font-weight: 600; font-size: .9rem; }
.balance-ok  { background: #ecfdf5; border: 1px solid #6ee7b7; color: #065f46; }
.balance-err { background: #fef2f2; border: 1px solid #fca5a5; color: #991b1b; }

/* Botón */
.stButton > button {
    background: linear-gradient(135deg, var(--blue), var(--purple)) !important;
    color: #fff !important; border: none !important; border-radius: 12px !important;
    padding: .7rem 2rem !important; font-size: 1.05rem !important; font-weight: 700 !important;
    width: 100% !important; box-shadow: 0 4px 15px rgba(37,99,235,.3) !important; transition: all .3s !important;
}
.stButton > button:hover { box-shadow: 0 8px 25px rgba(37,99,235,.45) !important; transform: translateY(-1px) !important; }

/* Resultado */
.resultado-box {
    background: linear-gradient(135deg, var(--blue-50), var(--purple-50));
    border: 2px solid var(--blue); border-radius: 20px;
    padding: 2rem; text-align: center;
    box-shadow: 0 4px 20px rgba(37,99,235,.12); margin: 1rem 0;
}
.resultado-label  { color: var(--gray-500); font-size: .9rem; text-transform: uppercase; letter-spacing: 2px; }
.resultado-valor  { color: var(--blue-900); font-size: 3.2rem; font-weight: 800; line-height: 1.2; }
.resultado-metodo { color: var(--purple); font-size: .9rem; margin-top: .4rem; font-weight: 600; }

/* Rutas */
.ruta-card  { background: var(--gray-50); border: 1px solid var(--gray-200); border-radius: 12px; padding: .8rem; text-align: center; margin-bottom: .5rem; }
.ruta-title { color: var(--gray-900); font-weight: 700; font-size: .95rem; }
.ruta-units { color: #059669; font-size: 1.4rem; font-weight: 700; }
.ruta-cost  { color: var(--gray-500); font-size: .8rem; }
.ruta-sub   { color: var(--purple); font-weight: 600; }



/* Descripción */
.desc-box   { text-align: center; background: var(--gray-50); border: 1px solid var(--gray-200); border-radius: 12px; padding: .6rem 1rem; margin-bottom: 1.5rem; font-size: .88rem; color: var(--gray-700); }
.desc-box b { color: var(--blue-900); }

</style>
"""