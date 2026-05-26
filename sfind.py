#!/usr/bin/env python3

import sys
import time
import requests
from concurrent.futures import ThreadPoolExecutor
import dns.resolver
import argparse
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

print("[+] Welcome to SFind")
time.sleep(1)

args = argparse.ArgumentParser(add_help=False)
args.add_argument("-m", required=False, type=str)
args.add_argument("-u", required=False, type=str)
args.add_argument("-w", required=False, type=str)
args.add_argument("-h", required=False, action='store_true')
ex_args = args.parse_args()
target = ex_args.u
mode = ex_args.m
wordlist = ex_args.w
help1 = ex_args.h

def dir_busting():
    print(f"[+] starting scan on {target}")
    def pinging():
        try:
            response = requests.get(target)
            if response.status_code == 200:
                print(f"[+] found {target}")
            else:
                print(f"[-] {target} not found")
        except KeyboardInterrupt:
            sys.exit()
    pinging()
    with open (wordlist, "r") as file:
        words = [word.strip() for word in file.readlines()]
    def scanning(word):
        try:
            trying = requests.get(f"{target}/{word}")
            valid_codes = {200, 301, 302, 403}
            if trying.status_code in valid_codes:
                print(f"[+] found {word} on server as {trying.status_code}")
            else:
                pass
        except ConnectionError:
            pass
        except KeyboardInterrupt:
            sys.exit()
    with ThreadPoolExecutor(max_workers=100) as executor:
        for w in words:
            executor.submit(scanning, w)
if mode == "dir":
    dir_busting()
def sub_busting():
    print(f"[+] starting scan on {target}")
    def pinging1():
        try:
            response1 = requests.get(target)
            if response1.status_code == 200:
                print(f"[+] found {target}")
            else:
                print(f"[-] {target} not found")
        except KeyboardInterrupt:
            sys.exit()
    pinging1()
    with open (wordlist, "r") as file:
        words1 = [word.strip() for word in file.readlines()]
    def scanning2(word1):
        try:
            fin_URL = re.search(r"https?://(?:www\.)?([^/]+)", target).group(1)
            resolver = dns.resolver.resolve(f"{word1}.{fin_URL}")
            if resolver:
                print(f"[+] {word1} is a valid subdomain")
                pass
        except dns.resolver.NXDOMAIN:
            pass
        except dns.resolver.NoAnswer:
            pass
        except KeyboardInterrupt:
            sys.exit()
    with ThreadPoolExecutor(max_workers=100) as executor:
        for w1 in words1:
            executor.submit(scanning2, w1)
if mode == "sub":
    sub_busting()
if help1:
    print("""
    
    ================================================================================
    -m to specify the mode, dir for directory searching, sub for subdomain searching
    ================================================================================
    -u to specify target URL (ex: https://youtube.com)
    ================================================================================
    -w to specify wordlist (Use full path)
    ================================================================================
    
    """)