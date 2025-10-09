# 🧠 OpenAI Agent Builder Onboarding

This repository demonstrates how to run a simple **OpenAI Agent** locally using the `@openai/agents` SDK.  
It is designed as a practical onboarding example for developers exploring the new **Agent Builder**, **AgentKit**, and **ChatKit** tools released by OpenAI.

---

## 🚀 Guía rápida (Quick Start)

1. Clona este repositorio:
   ```bash
   git clone https://github.com/elgolfillo/openai-agent-builder-onboarding.git
   cd openai-agent-builder-onboarding

	2.	Instala las dependencias:

npm install


	3.	Crea un archivo .env en la raíz con tu clave de OpenAI:

OPENAI_API_KEY=tu_clave_aqui


	4.	Ejecuta el agente de prueba:

node agent_builder_onboarding.mjs


	5.	Deberías ver una respuesta generada por tu agente, ejecutado localmente con el modelo GPT-5.

⸻

🧩 Estructura del proyecto

Archivo	Descripción
.env	Contiene tu clave privada de OpenAI (no debe subirse a GitHub).
.gitignore	Define los archivos y carpetas que no deben versionarse.
agent_builder_onboarding.mjs	Script principal que ejecuta el agente con el SDK.
package.json	Lista de dependencias del proyecto.
README.md	Documento de referencia (esta guía).


⸻

🧠 Sobre el agente

El agente incluido está configurado con el modelo GPT-5 y unas instrucciones básicas en español para simular un asistente técnico de onboarding.
Puedes modificar sus instrucciones dentro del archivo .mjs para adaptarlo a tus propios flujos, herramientas o estilo.

⸻

🧰 Stack utilizado
	•	Node.js (v22 o superior)
	•	@openai/agents — SDK oficial para agentes
	•	dotenv — manejo de variables de entorno
	•	ES Modules (ECMAScript)

⸻

💡 Próximos pasos
	•	Experimenta con los parámetros del agente (reasoning, store, modelSettings).
	•	Crea más agentes en Agent Builder.
	•	Exporta sus flujos y ejecútalos localmente con este mismo SDK.
	•	Integra ChatKit para desplegarlo en una web o app React.

⸻

📜 Autor

Jing Guan Chong
Data Engineer · Wrunity Technologies · MIT Professional Education Learning Facilitator
📧 jingguan.chong@gmail.com

⸻

🪪 Licencia

Este repositorio se distribuye bajo licencia MIT, con fines educativos y demostrativos.
