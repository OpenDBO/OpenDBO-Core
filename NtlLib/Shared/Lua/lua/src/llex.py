# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/llex.py

Python module, lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/llex.c` (599 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: llex.c,v 2.93 2015/05/22 17:45:56 roberto Exp $
# Lexical Analyzer
# See Copyright Notice in lua.h

llex_c = True
LUA_CORE = True

from lprefix import *  # noqa: F403 (it is fine)


import locale  # surely this is on PyPI
import string  # surely this is on PyPI

from lua import *  # noqa: F403 (it is fine)

from lctype import *  # noqa: F403 (it is fine)
from ldebug import *  # noqa: F403 (it is fine)
from ldo import *  # noqa: F403 (it is fine)
from lgc import *  # noqa: F403 (it is fine)
from llex import *  # noqa: F403 (it is fine)
from lobject import *  # noqa: F403 (it is fine)
from lparser import *  # noqa: F403 (it is fine)
from lstate import *  # noqa: F403 (it is fine)
from lstring import *  # noqa: F403 (it is fine)
from ltable import *  # noqa: F403 (it is fine)
from lzio import *  # noqa: F403 (it is fine)



next = lambda ls: (ls.current = zgetc(ls.z))



currIsNewline = lambda ls: (ls.current == '\n' or ls.current == '\r')


# ORDER RESERVED
static const char *const luaX_tokens [] = [  # initializer list, now a list
    "and", "break", "do", "else", "elseif",
    "end", "false", "for", "function", "goto", "if",
    "in", "local", "nil", "not", "or", "repeat",
    "return", "then", "true", "until", "while",
    "//", "..", "...", "==", ">=", "<=", "~=",
    "<<", ">>", "::", "<eof>",
    "<number>", "<integer>", "<name>", "<string>",
    ]


save_and_next = lambda ls: (save(ls, ls.current), next(ls))


def lexerror(ls, msg, token) -> "l_noret": ...


def save(ls, c) -> None:
    b = ls.buff
    if luaZ_bufflen(b) + 1 > luaZ_sizebuffer(b):
        newsize: "size_t" = None
        if luaZ_sizebuffer(b) >= MAX_SIZE/2:
            lexerror(ls, "lexical element too long", 0)
        newsize = luaZ_sizebuffer(b) * 2
        luaZ_resizebuffer(ls.L, b, newsize)
    b.buffer[luaZ_bufflen(b)++] = cast(char, c)


def luaX_init(L) -> None:
    i: "int" = None
    e = luaS_newliteral(L, LUA_ENV); /* create env name */
    luaC_fix(L, obj2gco(e)); /* never collect self name */
    for i in range(0, NUM_RESERVED):
        ts = luaS_new(L, luaX_tokens[i])
        luaC_fix(L, obj2gco(ts)); /* reserved words are never collected */
        ts.extra = cast_byte(i+1); /* reserved word */


def luaX_token2str(ls, token) -> "char":
    if token < FIRST_RESERVED:
        { /* single-byte symbols? */
    lua_assert(token == cast_uchar(token))
    return luaO_pushfstring(ls.L, "'%c'", token)
else:
    s = luaX_tokens[token - FIRST_RESERVED]
    if token < TK_EOS:
        /* fixed format (symbols and reserved words)? */
    return luaO_pushfstring(ls.L, "'%s'", s)
    else:
        /* names, strings, and numerals */
    return s


def txtToken(ls, token) -> "char":
    match token:
        case TK_NAME:
            case TK_STRING:
                pass  # TODO(snake): port the rest of this
        case TK_FLT:
            case TK_INT:
                pass  # TODO(snake): port the rest of this
        save(ls, '\0')
        return luaO_pushfstring(ls.L, "'%s'", luaZ_buffer(ls.buff))
        case _:
            return luaX_token2str(ls, token)


def lexerror(ls, msg, token) -> "l_noret":
    msg = luaG_addinfo(ls.L, msg, ls.source, ls.linenumber)
    if token:
        luaO_pushfstring(ls.L, "%s near %s", msg, txtToken(ls, token))
    luaD_throw(ls.L, LUA_ERRSYNTAX)


def luaX_syntaxerror(ls, msg) -> "l_noret":
    lexerror(ls, msg, ls.t.token)


#
# creates a new string and anchors it in scanner's table so that
# it will not be collected until the end of the compilation
# (by that time it should be anchored somewhere)
def luaX_newstring(ls, str, l) -> "TString":
    L = ls.L
    o: "TValue" = None
    /* entry for 'str' */
    ts = luaS_newlstr(L, str, l); /* create string */
    setsvalue2s(L, L.top += 1, ts); /* temporarily anchor it in stack */
    o = luaH_set(L, ls.h, L.top - 1)
    if ttisnil(o):
        { /* not in use yet? */
    # boolean value does not need GC barrier;
    # table has no metatable, so it does not need to invalidate cache
    setbvalue(o, 1); /* t[string] = True */
    luaC_checkGC(L)
else:
    { /* string already present */
ts = tsvalue(keyfromval(o)); /* re-use value previously stored */
L.top -= 1
/* remove string from stack */
return ts


#
# increment line number and skips newline sequence (any of
# \n, \r, \n\r, or \r\n)
def inclinenumber(ls) -> None:
    old = ls.current
    lua_assert(currIsNewline(ls))
    next(ls); /* skip '\n' or '\r' */
    if currIsNewline(ls) and ls.current != old:
        next(ls); /* skip '\n\r' or '\r\n' */
    if ls += 1.linenumber >= MAX_INT:
        lexerror(ls, "chunk has too many lines", 0)


def luaX_setinput(L, ls, z, source, firstchar) -> None:
    ls.t.token = 0
    ls.decpoint = '.'
    ls.L = L
    ls.current = firstchar
    ls.lookahead.token = TK_EOS
    /* no look-ahead token */
    ls.z = z
    ls.fs = None
    ls.linenumber = 1
    ls.lastline = 1
    ls.source = source
    ls.envn = luaS_newliteral(L, LUA_ENV); /* get env name */
    luaZ_resizebuffer(ls.L, ls.buff, LUA_MINBUFFER); /* initialize buffer */



#
# =======================================================
# LEXICAL ANALYZER
# =======================================================


def check_next1(ls, c) -> "int":
    if ls.current == c:
        next(ls)
        return 1
    else:
        return 0


#
# Check whether current char is in set 'set' (with two chars) and
# saves it
def check_next2(ls, set) -> "int":
    lua_assert(set[2] == '\0')
    if ls.current == set[0] or ls.current == set[1]:
        save_and_next(ls)
        return 1
    else:
        return 0


#
# change all characters 'from' in buffer to 'to'
def buffreplace(ls, from, to) -> None:
    if from != to:
        n = luaZ_bufflen(ls.buff)
        p = luaZ_buffer(ls.buff)
        while n -= 1:
            if p[n] == from:
                p[n] = to


buff2num = lambda b,o: (luaO_str2num(luaZ_buffer(b), o) != 0)

#
# in case of format error, try to change decimal point separator to
# the one defined in the current locale and check again
def trydecpoint(ls, o) -> None:
    old = ls.decpoint
    ls.decpoint = lua_getlocaledecpoint()
    buffreplace(ls, old, ls.decpoint); /* try decimal separator */
    if not buff2num(ls.buff, o):
        # format error with correct decimal point: no more options
        buffreplace(ls, ls.decpoint, '.'); /* undo change (for error message) */
        lexerror(ls, "malformed number", TK_FLT)


# LUA_NUMBER
#
# this function is quite liberal in what it accepts, as 'luaO_str2num'
# will reject ill-formed numerals.
def read_numeral(ls, seminfo) -> "int":
    obj: "TValue" = None
    expo = "Ee"
    first = ls.current
    lua_assert(lisdigit(ls.current))
    save_and_next(ls)
    if first == '0' and check_next2(ls, "xX"):
        /* hexadecimal? */
    expo = "Pp"
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        if check_next2(ls, expo):
            /* exponent part? */
        check_next2(ls, "-+"); /* optional exponent sign */
        if lisxdigit(ls.current):
            save_and_next(ls)
        elif ls.current == '.':
            save_and_next(ls)
        else:
            break
    save(ls, '\0')
    buffreplace(ls, '.', ls.decpoint); /* follow locale for decimal point */
    if not buff2num(ls.buff, obj):
        /* format error? */
    trydecpoint(ls, obj); /* try to update decimal point separator */
    if ttisinteger(obj):
        seminfo.i = ivalue(obj)
        return TK_INT
    else:
        lua_assert(ttisfloat(obj))
        seminfo.r = fltvalue(obj)
        return TK_FLT


#
# skip a sequence '[=*[' or ']=*]'; if sequence is wellformed, return
# its number of '='s; otherwise, return a negative number (-1 iff there
# are no '='s after initial bracket)
def skip_sep(ls) -> "int":
    count = 0
    s = ls.current
    lua_assert(s == '[' or s == ']')
    save_and_next(ls)
    while ls.current == '=':
        save_and_next(ls)
        count += 1
    return (ls.current == s) ? count : (-count) - 1


def read_long_string(ls, seminfo, sep) -> None:
    line = ls.linenumber; /* initial line (for error message) */
    save_and_next(ls); /* skip 2nd '[' */
    if currIsNewline(ls):
        /* string starts with a newline? */
    inclinenumber(ls); /* skip it */
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        match ls.current:
            case EOZ:
                { /* error */
            what = (seminfo ? "string" : "comment")
            msg = luaO_pushfstring(ls.L, "unfinished long %s (starting at line %d)", what, line)
            lexerror(ls, msg, TK_EOS)
            break
            /* to avoid warnings */
        case ']':
            if skip_sep(ls) == sep:
                save_and_next(ls); /* skip 2nd ']' */
                raise GotoError('endloop')  # python does not do goto. we are sorry.
            break
        case '\n':
            case '\r':
                pass  # TODO(snake): port the rest of this
            save(ls, '\n')
            inclinenumber(ls)
            if not seminfo:
                luaZ_resetbuffer(ls.buff)
                /* avoid wasting space */
            break
        case _:
            if seminfo:
                save_and_next(ls)
            else:
                next(ls)
endloop:
    pass  # TODO(snake): port the rest of this
if seminfo:
    seminfo.ts = luaX_newstring(ls, luaZ_buffer(ls.buff) + (2 + sep), luaZ_bufflen(ls.buff) - 2*(2 + sep))


def esccheck(ls, c, msg) -> None:
    if not c:
        if ls.current != EOZ:
            save_and_next(ls); /* add current to buffer for error message */
        lexerror(ls, msg, TK_STRING)


def gethexa(ls) -> "int":
    save_and_next(ls)
    esccheck (ls, lisxdigit(ls.current), "hexadecimal digit expected")
    return luaO_hexavalue(ls.current)


def readhexaesc(ls) -> "int":
    r = gethexa(ls)
    r = (r << 4) + gethexa(ls)
    luaZ_buffremove(ls.buff, 2); /* remove saved chars from buffer */
    return r


def readutf8esc(ls) -> "long":
    r: "long" = None
    i = 4
    /* chars to be removed: '\', 'u', '{', and first digit */
    save_and_next(ls); /* skip 'u' */
    esccheck(ls, ls.current == '{', "missing '{'")
    r = gethexa(ls); /* must have at least one digit */
    while (save_and_next(ls), lisxdigit(ls.current)):
        i += 1
        r = (r << 4) + luaO_hexavalue(ls.current)
        esccheck(ls, r <= 0x10FFFF, "UTF-8 value too large")
    esccheck(ls, ls.current == '}', "missing '}'")
    next(ls); /* skip '}' */
    luaZ_buffremove(ls.buff, i); /* remove saved chars from buffer */
    return r


def utf8esc(ls) -> None:
    buff = [None] * UTF8BUFFSZ  # was char[UTF8BUFFSZ]
    n = luaO_utf8esc(buff, readutf8esc(ls))
    while True:  # was: for(; n > 0; n--)  TODO(snake): figure out what this loop does
        /* add 'buff' to string */
    save(ls, buff[UTF8BUFFSZ - n])


def readdecesc(ls) -> "int":
    i: "int" = None
    r = 0
    /* result accumulator */
    for i in range(0, 3 and lisdigit(ls.current)):
        { /* read up to 3 digits */
    r = 10*r + ls.current - '0'
    save_and_next(ls)
esccheck(ls, r <= UCHAR_MAX, "decimal escape too large")
luaZ_buffremove(ls.buff, i); /* remove read digits from buffer */
return r


def read_string(ls, del, seminfo) -> None:
    save_and_next(ls); /* keep delimiter (for error messages) */
    while ls.current != del:
        match ls.current:
            case EOZ:
                lexerror(ls, "unfinished string", TK_EOS)
            break
            /* to avoid warnings */
            case '\n':
                case '\r':
                    lexerror(ls, "unfinished string", TK_STRING)
            break
            /* to avoid warnings */
            case '\\':
                { /* escape sequences */
            c: "int" = None
            /* final character to be saved */
            save_and_next(ls); /* keep '\\' for error messages */
            match ls.current:
                case 'a':
                    c = '\a'
                    raise GotoError('read_save')  # python does not do goto. we are sorry.
                case 'b':
                    c = '\b'
                    raise GotoError('read_save')  # python does not do goto. we are sorry.
                case 'f':
                    c = '\f'
                    raise GotoError('read_save')  # python does not do goto. we are sorry.
                case 'n':
                    c = '\n'
                    raise GotoError('read_save')  # python does not do goto. we are sorry.
                case 'r':
                    c = '\r'
                    raise GotoError('read_save')  # python does not do goto. we are sorry.
                case 't':
                    c = '\t'
                    raise GotoError('read_save')  # python does not do goto. we are sorry.
                case 'v':
                    c = '\v'
                    raise GotoError('read_save')  # python does not do goto. we are sorry.
                case 'x':
                    c = readhexaesc(ls)
                    raise GotoError('read_save')  # python does not do goto. we are sorry.
                case 'u':
                    utf8esc(ls)
                    raise GotoError('no_save')  # python does not do goto. we are sorry.
                case '\n':
                    case '\r':
                        pass  # TODO(snake): port the rest of this
                inclinenumber(ls); c = '\n'; goto only_save
                case '\\':
                    case '\"': case '\'':
                        pass  # TODO(snake): port the rest of this
                c = ls.current
                raise GotoError('read_save')  # python does not do goto. we are sorry.
                case EOZ:
                    raise GotoError('no_save')  # python does not do goto. we are sorry.
                    /* will raise an error next loop */
                case 'z':
                    { /* zap following span of spaces */
                luaZ_buffremove(ls.buff, 1); /* remove '\\' */
                next(ls); /* skip the 'z' */
                while lisspace(ls.current):
                    if currIsNewline(ls):
                        inclinenumber(ls)
                    else:
                        next(ls)
                raise GotoError('no_save')  # python does not do goto. we are sorry.
            case _:
                esccheck(ls, lisdigit(ls.current), "invalid escape sequence")
                c = readdecesc(ls); /* digital escape '\ddd' */
                raise GotoError('only_save')  # python does not do goto. we are sorry.
        read_save:
            pass  # TODO(snake): port the rest of this
        next(ls)
        # go through
        only_save:
            pass  # TODO(snake): port the rest of this
        luaZ_buffremove(ls.buff, 1); /* remove '\\' */
        save(ls, c)
        # go through
        break: "no_save:" = None
    case _:
        save_and_next(ls)
save_and_next(ls); /* skip delimiter */
seminfo.ts = luaX_newstring(ls, luaZ_buffer(ls.buff) + 1, luaZ_bufflen(ls.buff) - 2)


def llex(ls, seminfo) -> "int":
    luaZ_resetbuffer(ls.buff)
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        match ls.current:
            case '\n':
                case '\r': { /* line breaks */
            inclinenumber(ls)
            break
        case ' ':
            case '\f': case '\t': case '\v': { /* spaces */
        next(ls)
        break
    case '-':
        { /* '-' or '--' (comment) */
    next(ls)
    if ls.current != '-':
        return '-'
    # else is a comment
    next(ls)
    if ls.current == '[':
        { /* long comment? */
    sep = skip_sep(ls)
    luaZ_resetbuffer(ls.buff); /* 'skip_sep' may dirty the buffer */
    if sep >= 0:
        read_long_string(ls, None, sep); /* skip long comment */
        luaZ_resetbuffer(ls.buff); /* previous call may dirty the buff. */
        break
# else short comment
while not currIsNewline(ls) and ls.current != EOZ:
    next(ls); /* skip until end of line (or end of file) */
break
case '[':
    { /* long string or simply '[' */
sep = skip_sep(ls)
if sep >= 0:
    read_long_string(ls, seminfo, sep)
    return TK_STRING
elif sep != -1:
    /* '[=...' missing second bracket */
lexerror(ls, "invalid long string delimiter", TK_STRING)
return '['
case '=':
    next(ls)
    if check_next1(ls, '='):
        return TK_EQ
    else:
        return '='
case '<':
    next(ls)
    if check_next1(ls, '='):
        return TK_LE
    elif check_next1(ls, '<'):
        return TK_SHL
    else:
        return '<'
case '>':
    next(ls)
    if check_next1(ls, '='):
        return TK_GE
    elif check_next1(ls, '>'):
        return TK_SHR
    else:
        return '>'
case '/':
    next(ls)
    if check_next1(ls, '/'):
        return TK_IDIV
    else:
        return '/'
case '~':
    next(ls)
    if check_next1(ls, '='):
        return TK_NE
    else:
        return '~'
case ':
    ':
        pass  # TODO(snake): port the rest of this
    next(ls)
    if check_next1(ls, ':'):
        return TK_DBCOLON
    else:
        return ':'
case '"':
    case '\'': { /* short literal strings */
read_string(ls, ls.current, seminfo)
return TK_STRING
case '.':
    { /* '.', '..', '...', or number */
save_and_next(ls)
if check_next1(ls, '.'):
    if check_next1(ls, '.'):
        return TK_DOTS
        /* '...' */
    else:
        return TK_CONCAT
        /* '..' */
elif not lisdigit(ls.current):
    return '.'
else:
    return read_numeral(ls, seminfo)
case '0':
    case '1': case '2': case '3': case '4':
        pass  # TODO(snake): port the rest of this
case '5':
    case '6': case '7': case '8': case '9':
        pass  # TODO(snake): port the rest of this
    return read_numeral(ls, seminfo)
case EOZ:
    return TK_EOS
case _:
    if lislalpha(ls.current):
        { /* identifier or reserved word? */
    ts: "TString" = None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        save_and_next(ls)
    if not (lislalnum(ls.current)): break  # end of do-while
    ts = luaX_newstring(ls, luaZ_buffer(ls.buff), luaZ_bufflen(ls.buff))
    seminfo.ts = ts
    if isreserved(ts):
        /* reserved word? */
    return ts.extra - 1 + FIRST_RESERVED
    else:
        return TK_NAME
else:
    { /* single-char tokens (+ - / ...) */
c = ls.current
next(ls)
return c


def luaX_next(ls) -> None:
    ls.lastline = ls.linenumber
    if ls.lookahead.token != TK_EOS:
        { /* is there a look-ahead token? */
    ls.t = ls.lookahead
    /* use self one */
    ls.lookahead.token = TK_EOS
    /* and discharge it */
else:
    ls.t.token = llex(ls, ls.t.seminfo); /* read next token */


def luaX_lookahead(ls) -> "int":
    lua_assert(ls.lookahead.token == TK_EOS)
    ls.lookahead.token = llex(ls, ls.lookahead.seminfo)
    return ls.lookahead.token
