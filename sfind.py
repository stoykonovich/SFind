import requests
import argparse
import sys
from concurrent.futures import ThreadPoolExecutor
import time
import dns.resolver
import re

print(r"""


  /$$$$$$  /$$$$$$$$ /$$                 /$$
 /$$__  $$| $$_____/|__/                | $$
| $$  \__/| $$       /$$ /$$$$$$$   /$$$$$$$
|  $$$$$$ | $$$$$   | $$| $$__  $$ /$$__  $$
 \____  $$| $$__/   | $$| $$  \ $$| $$  | $$
 /$$  \ $$| $$      | $$| $$  | $$| $$  | $$
|  $$$$$$/| $$      | $$| $$  | $$|  $$$$$$$
 \______/ |__/      |__/|__/  |__/ \_______/


""")

print("[+] welcome to SFind")

args = argparse.ArgumentParser(add_help=False)
args.add_argument("-m", type=str, required=False)
args.add_argument("-u", type=str, required=False)
args.add_argument("-w", type=str, required=False)
args.add_argument("-h", required=False, action="store_true")
ex_args = args.parse_args()
mode = ex_args.m
URL1 = ex_args.u
wordlist = ex_args.w
help1 = ex_args.h
time.sleep(1)

def dir_busting():
    print(f"[+] scanning {URL1}")
    def pinging(URL1):
        try:
            response = requests.get(URL1)
            if response.status_code == 200:
                print(f"[+] {URL1} is alive")
            else:
                print(f"[-] {URL1} not found")
        except KeyboardInterrupt:
            sys.exit()
    pinging(URL1)
    with open(wordlist, "r") as f:
        words = [ word.strip() for word in f.readlines() ]
        def scanning(URL1, words):
            try:
                for word in words:
                    response1 = requests.get(f"{URL1}/{word}")
                    valid_responses = {200, 301, 302, 403}
                    if response1.status_code in valid_responses:
                        print(f"[+] {word} found on server")
                    else:
                        pass
            except requests.exceptions.ConnectionError:
                pass
            except KeyboardInterrupt:
                sys.exit()
        with ThreadPoolExecutor(max_workers=100) as executor:
            scanning(URL1, words)
if mode == "dir":
    dir_busting()
def sub_scan():
    print(f"[+] scanning {URL1}")
    def pinging1(URL1):
        try:
            response = requests.get(URL1)
            if response.status_code == 200:
                print(f"[+] {URL1} is alive")
            else:
                print(f"[-] {URL1} not found")
        except KeyboardInterrupt:
            sys.exit()
    pinging1(URL1)
    with open(wordlist, "r") as f:
        words = [ word.strip() for word in f.readlines() ]
        def sub_scan1(URL1, words):
            fin_URL = re.search(r"https?://(?:www\.)?([^/]+)", URL1).group(1)
            for word in words:
                try:
                    resolver = dns.resolver.resolve(f"{word}.{fin_URL}")
                    if resolver:
                        print(f"[+] {word} is a valid subdomain")
                        pass
                except dns.resolver.NXDOMAIN:
                    pass
                except dns.resolver.NoAnswer:
                    pass
                except KeyboardInterrupt:
                    sys.exit()
        with ThreadPoolExecutor(max_workers=100) as executor:
            sub_scan1(URL1, words)
if mode == "sub":
        sub_scan()

if help1:
    print("""
    
    ======================================================================
    -m to specify mode dir for dir searching, sub for sub domain searching
    ======================================================================
    -u to specify target URL
    ======================================================================
    -w to specify wordlist
    ======================================================================
      
    """)