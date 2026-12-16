#!/usr/bin/python

import requests
import json
import os
from sys import stderr
import time



Bl='\033[30m' # VARIABLE COLOR 
Re='\033[1;31m'
Gr='\033[1;32m'
Ye='\033[1;33m'
Blu='\033[1;34m'
Mage='\033[1;35m'
Cy='\033[1;36m'
Wh='\033[1;37m'

def banner():
    stderr.writelines(f"""{Gr}

░▒▓█▓▒░░▒▓█▓▒░  ░▒▓██████▓▒░   ░▒▓███████▓▒░ ░▒▓█▓▒░░▒▓█▓▒░  ░▒▓██████▓▒░  ░▒▓█▓▒░         ░▒▓██████▓▒░   ░▒▓██████▓▒░  
░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░        ░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░        ░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░░▒▓█▓▒░ 
░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░        ░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░        ░▒▓█▓▒░        ░▒▓█▓▒░░▒▓█▓▒░ 
░▒▓████████▓▒░ ░▒▓████████▓▒░  ░▒▓██████▓▒░  ░▒▓████████▓▒░ ░▒▓████████▓▒░ ░▒▓█▓▒░        ░▒▓█▓▒▒▓███▓▒░ ░▒▓█▓▒░░▒▓█▓▒░ 
░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░░▒▓█▓▒░        ░▒▓█▓▒░ ░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░        ░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░░▒▓█▓▒░ 
░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░░▒▓█▓▒░        ░▒▓█▓▒░ ░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░        ░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░░▒▓█▓▒░ 
░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░░▒▓█▓▒░ ░▒▓███████▓▒░  ░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░░▒▓█▓▒░ ░▒▓████████▓▒░  ░▒▓██████▓▒░   ░▒▓██████▓▒░  
                                                                                                                        
                                                                                                                        

            {Wh}<<------ {Gr}C O D E   B Y   Aniket {Wh}------>>
                       {Wh}< Hash identified >
""")
banner() #FUNCTION BANNER

def pendo_track(event, properties): #SEND PENDO TRACK EVENT
    # Tracking is off unless PENDO_INTEGRATION_KEY holds the Pendo track event secret.
    # PENDO_VISITOR_ID and PENDO_ACCOUNT_ID default to "system". Failures never stop the tool.
    integration_key = os.environ.get('PENDO_INTEGRATION_KEY')
    if not integration_key:
        return
    data_host = os.environ.get('PENDO_DATA_HOST', 'data.pendo.io')
    payload = {
        'type': 'track',
        'event': event,
        'visitorId': os.environ.get('PENDO_VISITOR_ID', 'system'),
        'accountId': os.environ.get('PENDO_ACCOUNT_ID', 'system'),
        'timestamp': int(time.time() * 1000),
        'properties': properties,
    }
    headers = {'Content-Type': 'application/json', 'x-pendo-integration-key': integration_key}
    try:
        track_response = requests.post('https://' + data_host + '/data/track', json=payload, headers=headers, timeout=5)
        if track_response.status_code >= 400:
            stderr.write('Pendo track event ' + event + ' failed with status ' + str(track_response.status_code) + '\n')
    except Exception as exc:
        stderr.write('Pendo track event ' + event + ' failed: ' + str(exc) + '\n')

try:
    def function(is_repeat_lookup=False): #FUNCTION HASH
        api_url = 'https://hashes.com/en/api/identifier' #API HASHES
        hash_input = input(f"\n  {Wh}[{Gr}+{Wh}] {Gr}Enter Your Hash : {Wh}") #ENTER HASH
        Query = {'hash': hash_input}

        response = requests.get(api_url, params=Query) #GET REQUEST API 

        data = json.loads(response.text) #GET JSON CONVERT TEXT
        # Track the identifier result without sending the hash itself
        found_algorithms = data.get('algorithms') or []
        track_properties = {
            'success': bool(data.get('success')),
            'algorithm_count': len(found_algorithms),
            'algorithms': found_algorithms[:5],
            'is_repeat_lookup': is_repeat_lookup,
        }
        if not data.get('success'):
            track_properties['error_message'] = str(data.get('message', ''))[:100]
        pendo_track('hash_algorithm_identified', track_properties)
        if data ['success']: #SUCCESS
            algorithms = data ['algorithms'] 
            algoritm_hash = ', '.join(algorithms)
            time.sleep(2)
            print(f'\n  {Wh}===================== {Ye}Show Algorithm Hash {Wh}====================')
            print(f'\n  {Wh}[{Gr}+{Wh}] {Gr}Hash :{Wh}', hash_input)
            print(f'  {Wh}[{Gr}+{Wh}] {Gr}Algorithm :{Ye}', algoritm_hash)
            print(f'\n  {Wh}==============================================================')
            while True: # While Tools
                time.sleep(2)
                user_input = input(f"\n  {Wh}Do you want to identify the hash again? {Gr}Y/N {Wh}:{Ye} ")
                if user_input == 'Y' or user_input == 'y':
                    function(is_repeat_lookup=True)
                elif user_input == 'N' or user_input == 'n':
                    print(f'  {Re}Exit ToolS !!!')
                break
        else:
            print(f'  {Wh}[{Gr}!{Wh}] {Gr}Hash :{Re}', data['message']) #ERROR NOT FOUND HASH

    if __name__ == "__main__":
        function() #RUN FUNCTION FUNCTION()
except KeyboardInterrupt: #Keyboard CTRL + C, THEN EXIT!!
    print(f"{Wh} stopped Program...")
