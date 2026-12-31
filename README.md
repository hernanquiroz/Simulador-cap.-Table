# Simulador de Estructura de Capital y Rondas de Inversión

Aplicación web interactiva desarrollada en Python y Streamlit para simular rondas de inversión de Capital Riesgo (Venture Capital) y Capital Privado. Permite modelar la dilución accionaria y proyectar retornos financieros en eventos de salida (Exit).

## 🚀 Características
- Cálculo automático de valuaciones Pre-Money y Post-Money.
- Simulación de dilución accionaria iterativa (Seed, Serie A, Serie B).
- Proyección de retornos financieros en escenarios de Exit (M&A o IPO).
- Visualización de datos financieros con gráficos interactivos (Plotly).

## 🛠️ Tecnologías
- **Backend/Lógica:** Python 3.10+
- **Frontend/UI:** Streamlit
- **Visualización:** Plotly, Pandas

## ⚙️ Instalación y Ejecución Local

1. Clonar el repositorio:
```bash
   git clone https://github.com/TU_USUARIO/simulador-cap-table.git
   cd simulador-cap-table
```

2. Crear entorno virtual e instalar dependencias:
```bash
   python -m venv venv
   source venv/bin/activate  # En Windows: venv\Scripts\activate
   pip install -r requirements.txt
```

3. Ejecutar la aplicación:
```bash
   streamlit run app.py
```

## 📊 Modelo Matemático
La aplicación utiliza transformaciones lineales iterativas para calcular la dilución:
$$ \%_{actual\_nuevo} = \%_{actual\_viejo} \times (1 - \frac{Inversión}{Pre\text{-}Money + Inversión}) $$
