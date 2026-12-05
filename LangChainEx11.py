import os # to read environment variables
import sys #to come out of the program if no API key is found

from dotenv import load_dotenv #to load environment variables(env) to .env file
from langchain_google_genai import ChatGoogleGenerativeAI #to use the Google Gemini API, ChatGoogleGenerativeAI(library) under Langchain(langchain_google_genai)

load_dotenv() ##to load the environment variables from the .env file

api_key = os.getenv("GEMINI_API_KEY") #to get the value of GEMINI_API_KEY from the environment variables

if not api_key:  #to check if the API key is not found, then exit the program with a message
    sys.exit("No GEMINI_API_KEY found. Copy .env.example to .env and add your key.")

#model is an instance(object) of the ChatGoogleGenerativeAI class, which is used to interact with the Google Gemini API. It is initialized with the model name, API key, and a timeout value. The model name is retrieved from the environment variable GEMINI_MODEL, and if it is not set, it defaults to "gemini-3.8-flash". The API key is passed to authenticate requests to the Google Gemini API, and the timeout value specifies how long to wait for a response before timing out.
##to create an instance of the ChatGoogleGenerativeAI class with the specified model, API key, and timeout
model = ChatGoogleGenerativeAI(
    model=os.getenv("GEMINI_MODEL", "gemini-3.8-flash"),
    api_key=api_key,
    timeout=60,
)

#To call a Model(llm or AI)- Calling the model's invoke method with a prompt to get a response from the model. The prompt is "In one sentence, what is a kirana shop?". The response is stored in the variable reply, and then the text of the response is printed to the console.
reply = model.invoke("In one sentence, what is a kirana shop?")

print(reply.text)  #to print the exact text of the response from the model excluding any additional information or metadata.


#os.getenv() → Reads an environment variable; uses the default if it isn't set.
#ChatGoogleGenerativeAI → Class.
##- in general-- To call someone/waking up someone-- invoke
#timeout=60 -- try until 60 seconds to get a response from the model, if not, then timeout.(stop trying)