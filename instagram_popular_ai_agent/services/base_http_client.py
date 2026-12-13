import requests 
from typing import Dict 
from urllib.parse import urlencode 

class BaseHTTPClient:
    def __init__(self, baseURL):
        self.baseURL = baseURL 

    def getCall(self, endpoint : str, qpParams : Dict = {}):
        response = requests.get(f"{self.baseURL}/{endpoint}?{urlencode(qpParams)}")
        response.raise_for_status()
        return response.json()

    @staticmethod 
    def downloadFile(url : str, fileName : str):
        response = requests.get(url, stream=True):
        with open(fileName, "wb") as f:
            for chunk in response.iter_content(chunk_size = 8192):
                f.write(chunk)
        return {
            "status": "succes",
            "message": f"{url} data written to {fileName}"
        }
    