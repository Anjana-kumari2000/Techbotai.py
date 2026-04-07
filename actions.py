from rasa_sdk import Action
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk.events import EventType
from typing import Any, Text, Dict, List
import openai

openai.api_key = "YOUR_API_KEY"

class ActionAskAI(Action):

    def name(self) -> Text:
        return "action_ask_ai"

    def run(self, dispatcher: CollectingDispatcher,
            tracker,
            domain: Dict[Text, Any]) -> List[EventType]:

        user_message = tracker.latest_message.get("text")

        prompt = f"""
        User Question: {user_message}

        Answer in this format:

        🔹 Problem Explanation:
        🔹 Possible Causes:
        🔹 Step-by-Step Solution:
        🔹 Extra Tips:
        """

        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )

        bot_reply = response["choices"][0]["message"]["content"]

        dispatcher.utter_message(text=bot_reply)

        return []