from pymongo import MongoClient

def get_mongo_client(host: str, port: int):
  client =  MongoClient(host=host, port=port)
  return client
client = get_mongo_client("localhost", 27017)
print(client)


def get_all_laureates(client: MongoClient) -> list[dict]:
    client = get_mongo_client('localhost', 27017)
laureates = get_all_laureates(client)
print(laureates[-1])
