# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/luac.py

Python module, lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/luac.c` (220 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: luac.c,v 1.52 2005/11/11 14:03:13 lhf Exp $
# Lua compiler (saves bytecodes to files; also list bytecodes)
# See Copyright Notice in lua.h

import errno  # surely this is on PyPI
import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

luac_c = True
LUA_CORE = True

from lua import *  # noqa: F403 (it is fine)
from lauxlib import *  # noqa: F403 (it is fine)

from ldo import *  # noqa: F403 (it is fine)
from lfunc import *  # noqa: F403 (it is fine)
from lmem import *  # noqa: F403 (it is fine)
from lobject import *  # noqa: F403 (it is fine)
from lopcodes import *  # noqa: F403 (it is fine)
from lstring import *  # noqa: F403 (it is fine)
from lundump import *  # noqa: F403 (it is fine)
from luac import *  # noqa: F403 (it is fine)

PROGNAME = "luac" /* default program name */
OUTPUT = PROGNAME ".out" /* default output file */

listing = 0
/* list bytecodes? */
dumping = 1
/* dump bytecodes? */
stripping = 0
/* strip debug information? */
Output = [ OUTPUT ]
/* default output file name */
output = Output
/* actual output file name */
progname = PROGNAME
/* actual program name */

def fatal(message) -> None:
    fprintf(stderr,"%s: %s\n",progname,message)
    exit(EXIT_FAILURE)

def cannot(what) -> None:
    fprintf(stderr,"%s: cannot %s %s: %s\n",progname,what,output,strerror(errno))
    exit(EXIT_FAILURE)

def usage(message) -> None:
    if *message=='-':
        fprintf(stderr,"%s: unrecognized option " LUA_QS "\n",progname,message)
    else:
        fprintf(stderr,"%s: %s\n",progname,message)
    fprintf(stderr, "usage: %s [options] [filenames].\n" "Available options are:\n" "  -        process stdin\n" "  -l       list\n" "  -o name  output to file " LUA_QL("name") " (default is \"%s\")\n" "  -p       parse only\n" "  -s       strip debug information\n" "  -v       show version information\n" "  --       stop handling options\n", progname,Output)
    exit(EXIT_FAILURE)

IS = lambda s: (strcmp(argv[i],s)==0)

def doargs(argc, argv) -> "int":
    i: "int" = None
    if argv[0]!=None and *argv[0]!=0:
        progname=argv[0]
    for i in range(1, argc):
        if *argv[i]!='-':
            /* end of options
            keep it */
        break
        elif IS("--"):
            /* end of options
            skip it */
            i += 1
            break
        elif IS("-"):
            /* end of options
            use stdin */
        break
        elif IS("-l"):
            /* list */
        listing += 1
        elif IS("-o"):
            /* output file */
            output=argv[i += 1]
            if output==None or *output==0:
                usage(LUA_QL("-o") " needs argument")
            if IS("-"):
                output=None
        elif IS("-p"):
            /* parse only */
        dumping=0
        elif IS("-s"):
            /* strip debug information */
        stripping=1
        elif IS("-v"):
            /* show version */
            print("%s  %s\n",LUA_VERSION,LUA_COPYRIGHT)
            if argc==2:
                exit(EXIT_SUCCESS)
        else:
            /* unknown option */
        usage(argv[i])
    if i==argc and (listing or not dumping):
        dumping=0
        argv[i -= 1]=Output
    return i

toproto = lambda L,i: (clvalue(L.top+(i)).l.p)

def combine(L, n) -> "Proto":
    if n==1:
        return toproto(L,-1)
    else:
        int i,pc
        f = luaF_newproto(L)
        setptvalue2s(L,L.top,f); incr_top(L)
        f.source=luaS_newliteral(L,"=(" PROGNAME ")")
        f.maxstacksize=1
        pc=2*n+1
        f.code=luaM_newvector(L,pc,Instruction)
        f.sizecode=pc
        f.p=luaM_newvector(L,n,Proto*)
        f.sizep=n
        pc=0
        for i in range(0, n):
            f.p[i]=toproto(L,i-n-1)
            f.code[pc += 1]=CREATE_ABx(OP_CLOSURE,0,i)
            f.code[pc += 1]=CREATE_ABC(OP_CALL,0,1,1)
        f.code[pc += 1]=CREATE_ABC(OP_RETURN,0,1,0)
        return f

def writer(L, p, size, u) -> "int":
    UNUSED(L)
    return (fwrite(p,size,1,u)!=1) and (size!=0)

@dataclass  # was a struct
class Smain:
    self.argc: "int" = None
    self.argv: "char" = None

def pmain(L) -> "int":
    struct Smain* s = (struct Smain*)lua_touserdata(L, 1)
    argc = s.argc
    argv = s.argv
    f: "Proto" = None
    i: "int" = None
    if not lua_checkstack(L,argc):
        fatal("too many input files")
    for i in range(0, argc):
        filename = IS("-") ? None : argv[i]
        if luaL_loadfile(L,filename)!=0:
            fatal(lua_tostring(L,-1))
    f=combine(L,argc)
    if listing:
        luaU_print(f,listing>1)
    if dumping:
        D = (output==None) ? stdout : fopen(output,"wb")
        if D==None:
            cannot("open")
        lua_lock(L)
        luaU_dump(L,f,writer,D,stripping)
        lua_unlock(L)
        if ferror(D):
            cannot("write")
        if fclose(D):
            cannot("close")
    return 0

# int main(int argc, char* argv[])
# {
# lua_State* L;
# struct Smain s;
# int i=doargs(argc,argv);
# argc-=i; argv+=i;
# if (argc<=0) usage("no input files given");
# L=lua_open();
# if (L==NULL) fatal("not enough memory for state");
# s.argc=argc;
# s.argv=argv;
# if (lua_cpcall(L,pmain,&s)!=0) fatal(lua_tostring(L,-1));
# lua_close(L);
# return EXIT_SUCCESS;
# }
# Lua 컴파일을 위해 추가한 함수
def ComplieLua(argc, argv) -> "int":
    L: "lua_State" = None
    struct Smain s
    i = doargs(argc,argv)
    argc-=i
    argv+=i
    if argc<=0:
        usage("no input files given")
    L=lua_open()
    if L==None:
        fatal("not enough memory for state")
    s.argc=argc
    s.argv=argv
    if lua_cpcall(L,pmain,s)!=0:
        #fatal(lua_tostring(L,-1));
        lua_close(L)
        return 0

    lua_close(L)
    return 1
