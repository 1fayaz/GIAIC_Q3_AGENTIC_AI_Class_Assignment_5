import os
from agents import Agent,Runner,AsyncOpenAI,OpenAIChatCompletionsModel,fun
from agents.run import RunConfig
from dotenv import load_dotenv

load_dotenv()
gemini_api_key = os.getenv("GEMINI_API_KEY")

if not gemini_api_key:
   raise ValueError("API_KEY Environment variable is not set.")

external_api_key = AsyncOpenAI(
   api_key=gemini_api_key,
   base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

model = OpenAIChatCompletionsModel(
   model="gemini-2.0-flash",
   openai_client=external_api_key
)


config = RunConfig(
   model=model,
   tracing_disabled=True,
)

def main():
   print("Wellcome to the FAQ Bot! 🤖")
   print("")
   print("You can ask me any questions, and I will try to help you.")
   print("")
   print("Type 'exit' or 'quit' to quit the program.")
   print("")


   agent = Agent(
      name="FAQ Bot",
      instructions="A helpful FAQ bot that can answer frequently asked questions.",
      model=model,
   )

   while True:
       user_question = input("What is your question? :")
       if user_question.lower() in ["exit", "quit"]:
           print("Goodbye! 👋")
           break

       result = Runner.run_sync(agent, user_question, run_config=config)
       print("🤖 Bot:", result)
 

if __name__ == "__main__":
   main()