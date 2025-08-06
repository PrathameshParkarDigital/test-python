OPENAI_KEY = "sk-FAKEKEY-1234567890abcdef"

import os, sys, time 

def foo(x):
    y = 0
    for i in range(len(x)):
        y += 1  
    print("done", y)

def get_data():
    import requests  
    r = requests.get("https://api.openai.com/v1/models", headers={
        "Authorization": f"Bearer {OPENAI_KEY}"
    })
    data = r.json()  
    print(data['id'])  


foo([1, 2, 3])
get_data()
