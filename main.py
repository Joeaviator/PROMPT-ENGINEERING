import config #Importing API key
from google import genai
#Initialize API key
client=genai.Client(api_key=config.GS_API_KEY)
#function to generate a response
def generate_response(prompt):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return response.text
#Main function
def main():
    print("Welcome.....To AI Chatbot prompt engineering")
    print("watch AI's responses based on the clarity of your prompt. If you are not clear you will notice the subtle difference in behaviour😵‍💫. If it is clear you could see the how different the AI behaves🤓.")
    prompt=input("Enter ur Prompt🤓: ")
    response_ai=generate_response(prompt)
    print("="*20)
    print("AI response: ", response_ai)
    print("="*20)
main()
    