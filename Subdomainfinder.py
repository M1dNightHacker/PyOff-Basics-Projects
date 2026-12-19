import argparse,requests

def Helpmenu():
    parser = argparse.ArgumentParser(description="SubDomain finder")
    parser.add_argument("domain", help="target: terget.com")
    parser.add_argument("-w","--wordlist", help="wordlist", required=True)
    parser.add_argument("-t","--timeout", type=float, default=3 ,help="timeout")
    return parser
parser = Helpmenu()
args = parser.parse_args()
def load_words(path):
    with open(
        path,"r",encoding="utf-8"
    ) as file:
        words = []
        for line in file:
            line = line.strip()
            if not line:
                continue
            if line.startswith("#"):
                continue
            words.append(line)
        return words

def subfinder(domain,words,timeout):
    found = []
    for word in words:
        host = f"https://{word}.{domain}"
        url = f"{host}"
        try:
            response = requests.get(
                url,
                timeout=timeout,
                allow_redirects=True
            )
            found.append((
                host,
                response.status_code
            ))
            print(f"[{response.status_code}] {host}")
        except requests.RequestException:
            pass
    return found


def main():
    words = load_words(
        args.wordlist
    )
    found =     subfinder(
        args.domain,
        words,
        args.timeout
    )
    print(f"\n Total subfind = {len(found)}")
if __name__ == "__main__":
    main()
