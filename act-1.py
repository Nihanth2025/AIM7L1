import google.generativeai as g
g.configure(api_key="AIzaSyDkpC5PHSEmqGW_FONRjJa8F0hNiwY44c0")

def gen(prompt):
    model=g.GenerativeModel(model_name="gemini-2.5-flash")
    response=model.generate_content(prompt)
    return response.text

print("Welcome to prompt engineering")
a=input("Enter a vague prompt(eg, what is orange) : ")
b=gen(a)
print(f"Vague Prompt : {a}\nAI response : {b}")

c=input("Enter a specific prompt(eg, what is the direction a magnetic needle always faces towards) : ")
d=gen(c)
print(f"Specific Prompt : {c}\nAI response : {d}")

e=input("Enter conextual prompt(eg, what is average horse power in rpm of racing cars for example BMW M5):")
f=gen(e)
print(f"Contextual Prompt : {e}\nAI response : {f}")