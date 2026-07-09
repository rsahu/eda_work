import httpx
class Client:
    def __init__(self,url='http://localhost:8000'):
        self.url=url
    def load_dataset(self,name):
        return httpx.post(f"{self.url}/load/{name}").json()
