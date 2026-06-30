# from openai import OpenAI

# client = OpenAI(
#     api_key = "",
# )

# completion = client.chat.completions.create(
#     model="gpt-3.5-turbo",
#     messages=[
#         {
#             "role": "system",
#             "content": "You are a virtual assistant,named jarvis skilled in in general like taks google cloud and alexa"
#         },
#         {
#             "role": "user",
#             "content": "what is coding"
#         }
#     ]
# )

# print(completion.choices[0].message.content)


# def ai(command):
#         from google import genai

#         client = genai.Client(api_key="")

#         response = client.models.generate_content(
#             model="gemini-2.5-flash",
#             contents= command
#         )

#         return response.text

# if __name__ == "__main__":
#         ai(command)    