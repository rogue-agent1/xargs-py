#!/usr/bin/env python3
"""Build and execute commands from stdin."""
import sys,subprocess,argparse,shlex
def main():
    p=argparse.ArgumentParser();p.add_argument("command",nargs="*",default=["echo"])
    p.add_argument("-n","--max-args",type=int,default=0);p.add_argument("-I","--replace",default=None)
    p.add_argument("-d","--delimiter",default=None);p.add_argument("-P","--parallel",type=int,default=1)
    a=p.parse_args();items=[]
    for line in sys.stdin:
        if a.delimiter: items.extend(line.strip().split(a.delimiter))
        else: items.extend(line.split())
    if a.replace:
        for item in items:
            cmd=[c.replace(a.replace,item) for c in a.command]
            subprocess.run(cmd)
    elif a.max_args:
        for i in range(0,len(items),a.max_args):
            subprocess.run(a.command+items[i:i+a.max_args])
    else: subprocess.run(a.command+items)
if __name__=="__main__": main()
