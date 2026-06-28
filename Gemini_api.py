import google.generativeai as genai

genai.configure(api_key="AIzaSyCDf4182BtIR9Vb6jQO-nHHbzl1toCtBHY")

model = genai.GenerativeModel("gemini-2.5-flash")
response = model.generate_content("what is the largest lake in the world?")
print(response.text)