import 'dotenv/config'; // Automatically loads variables from .env
//import { Agent, AgentInputItem, Runner } from "@openai/agents";
import readline from "readline";
import { Agent, Runner } from "@openai/agents";
import OpenAI from "openai";

// Initialize the client with your key from .env
const client = new OpenAI({ apiKey: process.env.OPENAI_API_KEY });

// 1️⃣ Define the agent
const wrunityHelper = new Agent({
  name: "Wrunity Helper",
  instructions:
    "Eres un asistente técnico de Wrunity Technologies. Tu tarea es responder preguntas sobre desarrollo en Python, FastAPI y AWS. Sé claro, breve y práctico. Si el usuario pregunta algo fuera de ese ámbito, responde educadamente que no está dentro de tu área técnica.",
  model: "gpt-5",
  modelSettings: {
    reasoning: { effort: "low" },
    store: true,
  },
});

// 2️⃣ Define the main function
export const runWorkflow = async (workflow) => {
  const conversationHistory = [
    {
      role: "user",
      content: [
        {
          type: "input_text",
          text: workflow.input_as_text,
        },
      ],
    },
  ];

  const runner = new Runner({
    traceMetadata: {
      __trace_source__: "agent-builder",
      workflow_id: "wf_68e80b994d4c8190b8ef8023631782a80c787b458648ebe5",
    },
  });

  const resultTemp = await runner.run(wrunityHelper, [...conversationHistory]);

  if (!resultTemp.finalOutput) {
    throw new Error("Agent result is undefined");
  }

  return resultTemp.finalOutput;
};

// 3️⃣ Run the agent with a question
const result = await runWorkflow({
  input_as_text: "Explícame cómo crear un endpoint básico en FastAPI.",
});

console.log("\n🧠 Wrunity Helper says:\n");
console.log(result);


// 4️⃣ Command line interface for continuous interaction
const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout,
});

const ask = async () => {
  rl.question("💬 Question for Wrunity Helper: ", async (q) => {
    if (!q.trim()) {
      rl.close();
      return;
    }
    const answer = await runWorkflow({ input_as_text: q });
    console.log("\n🧠 Wrunity Helper says:\n");
    console.log(answer);
    console.log("\n──────────────────────────────\n");
    ask();
  });
};

ask();s