from langchain_community.chat_models import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


class water_intake:
    def __init__(self):
        self.history = []
    
    def analyze(self,todays_total_intake_ml):
        llm = ChatOllama(model="llama3.2:1b",temperature = 0.5)
        
        prompt = ChatPromptTemplate.from_messages([
            ("system","""
         You are a helpful health assistant. Your job is to give friendly, practical hydration advice.
            Do not give medical diagnoses. Keep the response short, positive, and motivating.

            User context

            The user has consumed {todays_total_intake_ml} ml of water today.

            Task

            Based on general hydration best practices:

            Tell the user you have drank {todays_total_intake_ml} of water in total today then,
            
            Tell the user if they should drink more water or if they are doing well.

            If they should drink more, gently suggest it.

            If they are doing well, encourage them.

            Keep the response to 1–2 sentences.
            Use a friendly and supportive tone.
         """),
            ("user","{todays_total_intake_ml}")
        ])
        
        chain = prompt|llm|StrOutputParser()
        
        ai_message = chain.invoke({"todays_total_intake_ml": todays_total_intake_ml})
        
        return ai_message