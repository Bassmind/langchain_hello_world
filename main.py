from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI

load_dotenv()

def main():
    print("Hello from langchain-course!")

    #Test Data
    information = """
    Mamoru Oshii (押井守 Oshii Mamoru?, nacido en Tokio el 8 de agosto de 1951), es un director de cine, de televisión y escritor de origen japonés, famoso por sus historias con filosofías orientales. Ha dirigido un gran número de animes muy populares, entre ellos Ghost in the Shell, las películas de Patlabor, y la serie Urusei Yatsura. También mantiene la distinción de haber creado el primer OVA (anime producido exclusivamente para su venta en video), Dallos. Por su trabajo ha recibido numerosos premios y ha sido candidato a otros tan conocidos como la Palma de oro y el León de Oro.

    Actualmente vive en Atami, prefectura de Shizuoka, Japón, con sus dos perros, un basset hound llamado Gabriel y un perro mestizo llamado Daniel.
    """

    #Prompt
    summary_template = """Dada la informacion {information} acerca de una persona, quiero que crees lo siguiente:
    1. Un resumen corto.
    2. Dos hechos interesantes de la persona
    """

    #Creating PromptTemplate
    summary_prompt_template = PromptTemplate(
        input_variables=["information"], template=summary_template
    )

    #Defining ChatModel
    llm = ChatOpenAI(temperature=0, model = "gpt-5")

    #Chain. Passing information to summary_prompt_template, and the output (PromptValue) send it to llm
    chain = summary_prompt_template | llm
    response = chain.invoke(input={"information":information})

    print(response.content)

if __name__ == "__main__":
    main()
