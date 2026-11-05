#!/usr/bin/env python3
# Diffs one function with register names and symbols masked, then prints a table of which original
# register maps to which of ours. Run from wrbs-decomp after building.
#   usage: func_shape.py <unit> <function>
import sys,re,os,subprocess,difflib,collections
sys.path.insert(0,'tools')
from func_diff import read_function,BUILD
unit,fn=sys.argv[1],sys.argv[2]
ours_s=os.path.join(BUILD,'func_diff',unit+'.s')
dtk=os.path.abspath('build/tools/dtk.exe')
subprocess.run([dtk,'elf','disasm',os.path.join(BUILD,'src',unit+'.o'),ours_s],check=True,capture_output=True)
o=read_function(os.path.join(BUILD,'asm',unit+'.s'),fn); u=read_function(ours_s,fn)
def nsym(l): return re.sub(r'("[^"]*"|\.\.\.[\w.]+|\w+)@(ha|l|sda21)',r'S@\2',l)
def mask(l):
    l=nsym(l); return re.sub(r'\b[rf]\d+\b',lambda m:m.group(0)[0],l)
O=[mask(x) for x in o];U=[mask(x) for x in u]
print('lens',len(o),len(u))
sm=difflib.SequenceMatcher(None,O,U,autojunk=False)
m=collections.Counter()
for tag,a,b,c,d in sm.get_opcodes():
    if tag=='equal':
        for x,y in zip(o[a:b],u[c:d]):
            for p,q in zip(re.findall(r'\b[rf]\d+\b',x),re.findall(r'\b[rf]\d+\b',y)):
                if p!=q: m[(p,q)]+=1
    else:
        print('---',tag); 
        for x in o[a:b]: print(' -',x)
        for x in u[c:d]: print(' +',x)
print('regmap orig->ours:',sorted(m.items(),key=lambda kv:-kv[1])[:40])
