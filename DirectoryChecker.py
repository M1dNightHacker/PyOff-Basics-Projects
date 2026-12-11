import argparse,requests
from concurrent.futures import (ThreadPoolExecutor,as_completed)    

parser = argparse.ArgumentParser(description="directory/path checker")
parser.add_argument("-u","--url",required=True,help="enter the url of the target")
parser.add_argument("-w","--wordlist",help="/Path/to/word/list")
parser.add_argument("-t","--thread",type=int,default=50,help="set time out")
parser.add_argument("-T","--Timeout",type=float,default=2,help="set time out")
args = parser.parse_args()

