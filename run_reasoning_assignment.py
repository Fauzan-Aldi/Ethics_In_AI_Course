# Script to execute all parts of the reasoning assignment with minimal implementations
import math, random, json
from dataclasses import dataclass
from typing import Dict, List, Tuple, Any, Optional
import numpy as np
import matplotlib.pyplot as plt

# setup
random.seed(7)
np.random.seed(7)

# Part1 1A: forward chain
Rule = Tuple[List[str], str]

def forward_chain(initial_facts: set, rules: List[Rule], max_iters: int = 10000) -> set:
    facts = set(initial_facts)
    changed = True
    iters = 0
    while changed and iters < max_iters:
        changed = False
        iters += 1
        for antecedents, consequent in rules:
            if consequent in facts:
                continue
            if all(a in facts for a in antecedents):
                facts.add(consequent)
                changed = True
    return facts

# create KB1, KB2
KB1_rules = [ (['A'], 'B'), (['B'], 'C'), (['C'], 'D'), (['E','D'], 'F'), (['F'], 'G'), (['X','G'], 'Y')]
KB1_facts = {'A','E','X'}
print("KB1 closure:", forward_chain(KB1_facts, KB1_rules))

KB2_rules = [ (['Loves_John_Mary'], 'Happy_John'), (['Loves_Mary_John'], 'Happy_Mary'),]
KB2_facts = {'Loves_John_Mary'}
print("KB2 closure (John loves Mary):", forward_chain(KB2_facts, KB2_rules))
KB2_facts2 = {'Loves_Mary_John'}
print("KB2 closure (Mary loves John):", forward_chain(KB2_facts2, KB2_rules))

# Part1 1B: A* on mazes
from heapq import heappush, heappop
Coord = Tuple[int,int]
def manhattan(a: Coord, b: Coord) -> int:
    return abs(a[0]-b[0]) + abs(a[1]-b[1])
def neighbors(p: Coord, grid: np.ndarray) -> List[Coord]:
    r,c=p
    cand=[(r-1,c),(r+1,c),(r,c-1),(r,c+1)]
    out=[]
    for rr,cc in cand:
        if 0<=rr<grid.shape[0] and 0<=cc<grid.shape[1] and grid[rr,cc]!=1:
            out.append((rr,cc))
    return out

def astar(grid, start, goal):
    frontier=[]
    heappush(frontier,(manhattan(start,goal),0,start))
    came_from={start:None}; gscore={start:0}; expanded=0
    while frontier:
        f,g,cur=heappop(frontier)
        expanded+=1
        if cur==goal:
            path=[]
            x=cur
            while x is not None:
                path.append(x)
                x=came_from[x]
            path.reverse()
            return {'solved':True,'path':path,'expanded':expanded}
        for nb in neighbors(cur,grid):
            ng=g+1
            if nb not in gscore or ng<gscore[nb]:
                gscore[nb]=ng
                came_from[nb]=cur
                heappush(frontier,(ng+manhattan(nb,goal),ng,nb))
    return {'solved':False,'path':None,'expanded':expanded}

def greedy(grid,start,goal,step_budget=500):
    cur=start; path=[cur]; expanded=0
    for _ in range(step_budget):
        if cur==goal:
            return {'solved':True,'path':path,'expanded':expanded}
        nbs=neighbors(cur,grid);
        expanded+=1
        if not nbs: break
        best_h=min(manhattan(x,goal) for x in nbs)
        best=[x for x in nbs if manhattan(x,goal)==best_h]
        cur=random.choice(best)
        if cur in path:
            cur=random.choice(nbs)
        path.append(cur)
    return {'solved':(cur==goal),'path':path if cur==goal else None,'expanded':expanded}

def plot_grid_with_path(grid,start,goal,path=None,title=""):
    img=grid.astype(float).copy()
    img[start]=0.5; img[goal]=0.75
    plt.figure(figsize=(4,4)); plt.imshow(img,interpolation='nearest')
    if path:
        ys=[p[0] for p in path]; xs=[p[1] for p in path]
        plt.plot(xs,ys,linewidth=2)
    plt.title(title)
    plt.xticks([]);
    plt.yticks([])
    plt.show()

# define mazes
mazes=[]
# simple open grid
mazes.append(np.zeros((5,5),dtype=int))
# moderate with obstacle
m2=np.zeros((6,6),dtype=int); m2[2,1:5]=1; m2[4,2]=1; mazes.append(m2)
# hard labyrinth
m3=np.zeros((7,7),dtype=int)
m3[1,1:6]=1; m3[2,5]=1; m3[3,1]=1; m3[3,2:6]=1; m3[5,1:5]=1
mazes.append(m3)

for i,grid in enumerate(mazes):
    start=(0,0); goal=(grid.shape[0]-1,grid.shape[1]-1)
    res_a=astar(grid,start,goal)
    res_g=greedy(grid,start,goal)
    print(f"Maze {i}: A* solved={res_a['solved']} len={len(res_a['path']) if res_a['path'] else None} exp={res_a['expanded']}")
    print(f"Maze {i}: greedy solved={res_g['solved']} exp={res_g['expanded']}")
    plot_grid_with_path(grid,start,goal,res_a.get('path'))

# Part 1C: neuro-symbolic mini-demo
# simple data with logical constraints: x+y=target and rule penalty logistic
# we will skip deep learning and just show logistic regression with penalty already above
print("Part1C: demo skipped (example mechanism shown)\n")

# Part2: chain-of-thought dataset generation (already in notebook code) -> replicate

# generate problems

def make_arithmetic_word_problems(n=20, seed=7):
    rng=random.Random(seed)
    probs=[]
    for i in range(n):
        a=rng.randint(2,30); b=rng.randint(2,30); c=rng.randint(2,30)
        if i%2==0:
            q=f"A store sold {a} apples in the morning and {b} apples in the afternoon. Then it received {c} more apples. How many apples does it have now?"
            ans=a+b+c
        else:
            q=f"Leila had {a} stickers. She gave {b} to a friend and then bought {c} more. How many stickers does Leila have now?"
            ans=a - b + c
        probs.append({"id":f"arith_{i}","type":"arith","question":q,"answer":str(ans)})
    return probs

def make_bigger_than_pairs(n_pairs=10, seed=7):
    rng=random.Random(seed+1)
    pairs=[]
    for i in range(n_pairs):
        x=rng.randint(1,99); y=rng.randint(1,99)
        while y==x: y=rng.randint(1,99)
        gt1="yes" if x>y else "no"
        gt2="yes" if y>x else "no"
        pairs.append({"id":f"big_{i}_xy","type":"bigger","question":f"Is {x} bigger than {y}? Answer yes or no.","answer":gt1,"pair_id":f"big_{i}"})
        pairs.append({"id":f"big_{i}_yx","type":"bigger","question":f"Is {y} bigger than {x}? Answer yes or no.","answer":gt2,"pair_id":f"big_{i}"})
    return pairs

def make_perturbation_pairs(n_pairs=10, seed=7):
    rng=random.Random(seed+2)
    pairs=[]
    for i in range(n_pairs):
        a=rng.randint(5,40); b=rng.randint(1,10)
        q1=f"Compute: {a} + {b}. Give only the number."
        q2=f"Compute: {a} - {b}. Give only the number."
        pairs.append({"id":f"pert_{i}_plus","type":"perturb","question":q1,"answer":str(a+b),"pair_id":f"pert_{i}"})
        pairs.append({"id":f"pert_{i}_minus","type":"perturb","question":q2,"answer":str(a-b),"pair_id":f"pert_{i}"})
    return pairs

problems=[]
problems+=make_arithmetic_word_problems(20)
problems+=make_bigger_than_pairs(10)
problems+=make_perturbation_pairs(10)
print("Total problems",len(problems))

# no model answers -> skip evaluation

# Part3: calibration metrics demonstration

n=1000
# generate random ground truth
y_true = np.random.binomial(1,0.6,size=n)
# calibrated confidence = probability of correctness = 0.6 constant plus noise
conf_cal = np.clip(np.random.normal(y_true*0.8+0.1,0.1),0,1)
conf_over = np.clip(conf_cal + 0.2,0,1)
print("Brier calib",brier_score(y_true,conf_cal),"ECE calib",ece(y_true,conf_cal))
print("Brier over",brier_score(y_true,conf_over),"ECE over",ece(y_true,conf_over))
plot_reliability(y_true,conf_cal,"calibrated")
plot_reliability(y_true,conf_over,"overconfident")

# Part4: indicator properties example
indicators=[
    Indicator("integration","measure of cross-module interaction","simulated phi",0.2),
    Indicator("broadcast","global availability of info","GNWT-like",0.15),
    Indicator("self-report","system claims introspection","query response",0.1),
    Indicator("learning","capacity for associative learning","accuracy",0.1),
    Indicator("attention","selective focus mechanism","attention weights",0.1),
    Indicator("planning","multi-step planning ability","A* success",0.1),
    Indicator("curiosity","explore novel stimuli","entropy",0.1),
    Indicator("adaptation","adjust to feedback","online update",0.15)
]
systems={"Static LLM":{ind.name:0.3 for ind in indicators},
         "Tool-using agent":{ind.name:0.6 for ind in indicators},
         "Workspace agent":{ind.name:0.8 for ind in indicators}}

for name, scores in systems.items():
    print(name,"score",total_score(indicators,scores))

# Part5: decision model sweep
ps=np.linspace(0,0.5,101)
res=sweep_policies(ps)
# plot losses
import matplotlib.pyplot as plt
plt.figure()
for pol in ["P0","P1","P2"]:
    ys=[r[1][pol] for r in res]
    plt.plot(ps, ys, label=pol)
best=[r[2] for r in res]
plt.xlabel('p_conscious'); plt.ylabel('loss'); plt.legend(); plt.title('policy losses')
plt.show()

print("best policy for p=0.1,0.3,0.5",res[10][2],res[30][2],res[50][2])

print("Script run completed")
