"""Syntax of primitive recursive graphs, with bounded arithmetic matrices.

The graph is a formula over zero, successor, addition, multiplication, equality
and strict order. There are no function symbols for subroutines. A trace stores
upper bounds on the local witnesses. Existence of witnesses within a bound is
checked in the formula, including the base call and every step of a recursion.
"""
from dataclasses import dataclass
import re
from append import *

def many(bound,names,t):
    for v in reversed(names):
        t=be(S(bound),v,t)
    return t

def letters(prefix,count):
    return tuple(prefix+str(j) for j in range(count))

def paired(c):
    return many(c,["fieldX","fieldY"],eq(c,pair("fieldX","fieldY")))

@dataclass(frozen=True)
class Program:
    name:str
    arity:int
    op:str
    parts:tuple=()
    slot:int=-1
    def __post_init__(self):
        if not re.fullmatch("[A-Za-z][A-Za-z0-9]*",self.name): raise ValueError("identifier")
        if type(self.arity) is not int or self.arity<0: raise ValueError("arity")
        if type(self.slot) is not int: raise ValueError("slot")
        if type(self.parts) is not tuple or not all(isinstance(p,Program) for p in self.parts):
            raise ValueError("children")
        if self.op!="proj" and self.slot!=-1: raise ValueError("unexpected slot")
        if self.op=="comp":
            if not self.parts or self.parts[0].arity!=len(self.parts)-1: raise ValueError("head")
            if any(p.arity!=self.arity for p in self.parts[1:]): raise ValueError("subroutine")
        elif self.op=="rec":
            if len(self.parts)!=2 or self.arity==0: raise ValueError("recursion")
            if self.parts[0].arity!=self.arity-1 or self.parts[1].arity!=self.arity+1:
                raise ValueError("recursion arities")
        elif self.parts: raise ValueError("unexpected children")
        elif self.op=="proj":
            if not 0<=self.slot<self.arity: raise ValueError("projection")
        elif self.op!="zero":
            arities={"succ":1,"add":2,"mul":2,"pair":2,"fst":1,"snd":1,"beta":3,"countStep":4}
            if self.op not in arities or self.arity!=arities[self.op]:
                raise ValueError("symbol or arity")
    @property
    def depth(self):
        return 1+max((p.depth for p in self.parts),default=-1)
    @property
    def inputs(self): return letters("argIn",self.arity)
    def call(self,code,*args): return use(self.name+code,*args)
    def elementary(self,args):
        if self.op=="zero": return z
        if self.op=="proj": return args[self.slot]
        return {"succ":S,"add":add,"mul":mul,"pair":pair}[self.op](*args)
    def comb(self,args,ys,out):
        assert self.op=="comp" and len(ys)==len(self.parts)-1
        return [(g,args,v) for g,v in zip(self.parts[1:],ys)]+[(self.parts[0],ys,out)]
    def terms(self,args,ys,out):
        return all_of(*(p.holds(xs,y) for p,xs,y in self.comb(args,ys,out)))
    def comp_rhs(self,args,out):
        ys=letters("component",len(self.parts)-1)
        return U(" ".join(ys),self.terms(args,ys,out))
    def fields(self):
        return tuple(x+str(self.depth) for x in ("rowB","rowC","rowI","rowX","rowY","rowT"))
    def initial(self,xs,w,B,C):
        _,_,_,x,_,t=self.fields()
        return many(w,[x,t],con(beta(B,C,z,x),self.parts[0].graph(xs,x,t)))
    def row(self,xs,w,B,C,j):
        _,_,_,x,y,t=self.fields()
        return many(w,[x,y,t],all_of(beta(B,C,j,x),beta(B,C,S(j),y),
                                    self.parts[1].graph((*xs,j,x),y,t)))
    def rows(self,xs,k,w,B,C):
        i=self.fields()[2]
        return ba(k,i,self.row(xs,w,B,C,i))
    def record(self,xs,k,out,w,B,C):
        return all_of(lt(z,C),beta(B,C,k,out),self.initial(xs,w,B,C),self.rows(xs,k,w,B,C))
    def graph(self,args,out,w):
        assert len(args)==self.arity
        if self.op=="comp":
            prefix="c"+str(self.depth)
            ys=letters(prefix+"v",len(self.parts)-1)
            ts=letters(prefix+"w",len(self.parts))
            body=all_of(*(p.graph(xs,y,t) for (p,xs,y),t in zip(self.comb(args,ys,out),ts)))
            return many(w,ys+ts,body)
        if self.op=="rec":
            B,C,*_=self.fields()
            return many(w,[B,C],self.record(args[:-1],args[-1],out,w,B,C))
        if self.op=="beta": return beta(*args,out)
        if self.op=="countStep":
            test=beta(*args[:3],one)
            return con(imp(test,eq(out,S(args[3]))),imp(contrary(test),eq(out,args[3])))
        if self.op in ("fst","snd"):
            c=args[0]
            h=eq(c,pair("fieldX","fieldY"))
            rules=ba(S(c),"fieldX",ba(S(c),"fieldY",
                 imp(h,eq(out,"fieldX" if self.op=="fst" else "fieldY"))))
            return con(rules,imp(contrary(paired(c)),eq(out,z)))
        return eq(out,self.elementary(args))
    def holds(self,args,out):
        w="certified"
        return ex(w,self.graph(args,out,w))
    def total(self,args):
        return ex("computed",self.holds(args,"computed"))
    def same(self,args,x,y):
        return imp(con(self.holds(args,x),self.holds(args,y)),eq(x,y))
    def rhs(self,xs,k,out):
        x="previous"
        return ex(x,con(self.holds((*xs,k),x),self.parts[1].holds((*xs,k,x),out)))
    def info(self):
        return dict(name=self.name,arity=self.arity,op=self.op,slot=self.slot,
                    parts=[p.name for p in self.parts])

def load_programs(spec):
    by_name={}
    for row in spec:
        if set(row)!={"name","arity","op","slot","parts"}: raise ValueError("record")
        if row["name"] in by_name: raise ValueError("duplicate name")
        if not isinstance(row["parts"],list): raise ValueError("parts")
        try: children=tuple(by_name[x] for x in row["parts"])
        except KeyError: raise ValueError("out-of-order or missing call") from None
        f=Program(row["name"],row["arity"],row["op"],children,row["slot"])
        by_name[f.name]=f
    return tuple(by_name.values())
