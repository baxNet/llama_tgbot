import os
from dotenv import load_dotenv
import requests
import asyncio
import aiohttp

class SmallGroq:
    def __init__(self):

        load_dotenv()
        self.GROQ_API_TOKEN = os.getenv("GROQ_API_TOKEN")
        self.PROXY = os.getenv("PROXY")
        self.proxies = {
            "http": self.PROXY,
            "https": self.PROXY,
        }
        self.headers = {
            'Authorization': 'Bearer ' + self.GROQ_API_TOKEN,
            # Already added when you pass json=
            # 'Content-Type': 'application/json',
        }
    async def llama33_ask(self, message):
        json_data = {
            'messages': [
                {
                    'role': 'user',
                    'content': message,
                },
            ],
            'model': 'llama-3.3-70b-versatile',
        }
        async with aiohttp.ClientSession() as session:
            async with session.post('https://api.groq.com/openai/v1/chat/completions', headers=self.headers, json=json_data, proxy=self.proxies['http']) as response:
                if response.status == 200:
                    ans = await response.json()
                    return ans['choices'][0]['message']['content']
                else:
                    return f'Ошибка {response.status_code}'


        # Ниже приведён синхронный (блокирующий основной процесс) код
        # response = requests.post(
        #     'https://api.groq.com/openai/v1/chat/completions',
        #     headers=self.headers,
        #     json=json_data,
        #     proxies=self.proxies
        # )
        # if response.status_code == 200:
        #     return response.json()['choices'][0]['message']['content']
        # else:
        #     return f'Ошибка {response.status_code}'

