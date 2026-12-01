with open("2026/inputs/day1.txt", "r") as file:
    ids = [int(x) for x in file.readlines()]

def solve(IsPart2: bool):
    uniques = list(set(ids))
    uniques.sort(key=lambda x:ids.count(x), reverse=(not IsPart2))
    print(uniques[0]*uniques[1]*uniques[2])

solve(False)
solve(True)
###
# Day 1 JS:
# ((a,c)=>(s=>[s.slice(0,3),s.slice(-3)].map(g=>g.reduce((p,v)=>p*v,1)))([...new Set(a)].sort((x,y)=>c[y]-c[x])))((a=document.getElementsByTagName("pre")[0].innerText.split("\n\n")[0].split("\n").map(Number).filter(x=>x!=0)),a.reduce((m,v)=>((m[v]=(m[v]||0)+1),m),{}))
###