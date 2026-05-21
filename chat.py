from groq import Groqclient
import questionary
from docx_handler import DocxManager
from xlsx_handler import XlsxManager


api_key = ""
model = ""

api_key = input("Please, enter your api key: ")

model = input("Please, enter your model: ")

client = Groqclient(
    api_key, model
)

choice = questionary.select(
    "what do you want to do?",
    choices=["Create excel", "Edit excel", "Create word", "Edit word"]
).ask()

if choice == "Create excel":

    pass

elif choice == "Edit excel":
    pass