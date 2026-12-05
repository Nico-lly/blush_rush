import http.client
from dotenv import load_dotenv
import os

conn = http.client.HTTPSConnection("api.awin.com")

payload = """{\n \"filters\": {\n  \"advertiserIds\": [\n   1\n  ],\n  \"exclusiveOnly\": true,\n  \"membership\": \"joined\",
\n  \"regionCodes\": [\n   \"string\"\n  ],\n  \"status\": \"active\",\n  \"type\": \"promotion\",\n  \"updatedSince\": 
\"yyyy-MM-dd\"\n },\n \"pagination\": {\n  \"page\": 1,\n  \"pageSize\": 10\n }\n}"""

headers = {
    'accept': "application/json",
    'content-type': "application/json"
    }

conn.request("POST", "/publisher/%7BpublisherId%7D/promotions", payload, headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))

token =  os.getenv('AWIN_API_TOKEN')