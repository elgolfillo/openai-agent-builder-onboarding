# 🧠 OpenAI Agent Builder Onboarding (Python)

Este repositorio muestra cómo ejecutar localmente un agente creado con **OpenAI Agent Builder**, ahora completamente migrado a **Python** usando el paquete `openai-agents` y gestionado con **Poetry**.

---

## 🚀 Guía rápida

1. Clona el repositorio:
   ```bash
   git clone https://github.com/elgolfillo/openai-agent-builder-onboarding.git
   cd openai-agent-builder-onboarding
   ```
2. Instala las dependencias con Poetry:
   ```bash
   poetry install
   ```
3. Crea un archivo `.env` en la raíz con tu clave de OpenAI:
   ```bash
   OPENAI_API_KEY=tu_clave_aqui
   ```
4. Ejecuta el agente:
   ```bash
   poetry run python test_agent.py
   ```
5. El script imprimirá una respuesta inicial y luego podrás seguir interactuando con el agente desde la terminal. Para salir, envía una línea vacía o pulsa `Ctrl+C`.

---

## 🧩 Estructura del proyecto

- `.env` – Variables de entorno (no versionar).
- `.gitignore` – Reglas adaptadas a entornos Python y Poetry.
- `pyproject.toml` / `poetry.lock` – Metadatos del proyecto y dependencias bloqueadas.
- `test_agent.py` – Script principal que ejecuta el agente y expone una CLI interactiva.
- `README.md` – Esta guía.

---

## 🧠 Sobre el agente

El agente **Wrunity Helper** está configurado con el modelo `gpt-5`, instrucciones en español y ajuste de razonamiento en modo `low`. Mantiene el mismo comportamiento que la versión previa en JavaScript, mostrando una respuesta inicial y permitiendo consultas posteriores dentro de la misma sesión.

---

## 🧰 Stack utilizado

- Python 3.10+
- Poetry 2.x como gestor de dependencias
- `openai-agents` – SDK oficial para agentes en Python
- `pydantic` – Validación de entradas
- `python-dotenv` – Gestión de variables de entorno

---

## 💡 Próximos pasos sugeridos

- Ajustar las instrucciones del agente para tu caso de uso.
- Incorporar nuevas herramientas en Agent Builder y probarlas localmente.
- Añadir pruebas unitarias con `pytest` para validar flujos específicos.

---

## 📜 Autoría

Jing Guan Chong  
Data Engineer · Wrunity Technologies · MIT Professional Education Learning Facilitator  
📧 jingguan.chong@gmail.com

---

## 🪪 Licencia

Este repositorio se distribuye bajo licencia MIT con fines educativos y demostrativos.
