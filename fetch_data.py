import requests
import json
import os

def fetch_pokemon():
    # url for the api for porygon-z data
    url = "https://pokeapi.co/api/v2/pokemon/porygon-z"
    
    # make a get request to the url
    response = requests.get(url)
    
    #convert the response to json format
    data = response.json()
    
     #print the data to the terminal
    print(json.dumps(data, indent=4))
    
    #create a folder called data if it doesn't exist
    os.makedirs("data", exist_ok=True)
    
    #save the data to a file called porygon-z.json in the data folder
    with open("data/porygon-z.json", "w") as f:
        json.dump(data, f, indent=4)

#run the function
if __name__ == "__main__":
    fetch_pokemon()
