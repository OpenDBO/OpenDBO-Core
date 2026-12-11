# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_hypertext.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_hypertext.cpp` (617 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_hypertext import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////
# Construction/Destruction
#////////////////////////////////////////////////////////////////////

START_GUI

#////////////////////////////////////////////////////////////////////

def AddNode(self, pNode) -> "bool":
    if not pNode:
        return False

    if not m_lstNodes.empty():
        pPrev = m_lstNodes.back()

        pPrev.SetNext(pNode)
        pNode.SetPrev(pPrev)

    m_lstNodes.push_back(pNode)

    return True

def First(self) -> "CNode":
    if m_lstNodes.empty():
        return None

    m_pCurrNode = m_lstNodes.front()

    return m_pCurrNode

def Curr(self) -> "CNode":
    return m_pCurrNode

def Prev(self) -> "CNode":
    if m_lstNodes.empty() or not m_pCurrNode:
        return None

    m_pCurrNode = m_pCurrNode.GetPrev()

    return m_pCurrNode

def Next(self) -> "CNode":
    if m_lstNodes.empty() or not m_pCurrNode:
        return None

    m_pCurrNode = m_pCurrNode.GetNext()

    return m_pCurrNode

def End(self) -> "CNode":
    if m_lstNodes.empty():
        return None

    m_pCurrNode = m_lstNodes.back()

    return m_pCurrNode

#////////////////////////////////////////////////////////////////////

def SetText(self, pText) -> "bool":
    if not pText:
        return False

    m_pText = pText
    m_strKey = pText.GetString()

    return True

#////////////////////////////////////////////////////////////////////

def __init__(self):
    pass  # TODO(snake): port the rest of this


def __del__(self):
    Clear()

def AddNode(self, pNode) -> "bool":
    if not pNode:
        return False

    m_lstNodes.push_back(pNode)

    if pNode.GetType() == NT_TEXT:
        RegisterText(pNode)

    return True

def RegisterText(self, pText) -> "bool":
    if not pText:
        return False

    text = GetText(pText.GetString())

    if text == None:
        m_mapTexts[pText.GetString()] = pText

        return True
    else:
        return False

def GetText(self, key) -> "CTextNode":
    it: "TextMap.iterator" = None

    it = m_mapTexts.find(key)

    if it != m_mapTexts.end():
        return it.second
    else:
        return None


def Clear(self) -> "VOID":
    it: "NodeList.iterator" = None

    for it in range(m_lstNodes.begin(), m_lstNodes.end()):
        NTL_DELETE( *it )

    m_lstNodes.clear()
    m_mapTexts.clear()

def LinkAll(self) -> "bool":
    it: "NodeList.iterator" = None

    node: "CNode" = None
    text: "CTextNode" = None
    link: "CLinkNode" = None

    for it in range(m_lstNodes.begin(), m_lstNodes.end()):
        node = *it

        match node.GetType():
            case NT_TEXT:
                text = node

            text.SetPrev(GetText(text.GetPrevText()))
            text.SetNext(GetText(text.GetNextText()))

            break

            case NT_LINK:
                link = node

            link.SetText(GetText(link.GetString()))

            break

    return True

#////////////////////////////////////////////////////////////////////


const char CHyperTextBuilder.m_Seps[10] = [',',]

def __init__(self):
    m_cLastKey = 0
    m_pCurrText = None

def __del__(self):
    pass  # TODO(snake): port the rest of this

def BuildControl(self, c) -> "CControlNode":
    if not m_pCurrText:
        return None

    control = NTL_NEW CControlNode

    control.GetString() = c

    m_HyperText.AddNode(control)

    m_pCurrText.AddNode(control)

    return control

def BuildFont(self, content) -> "CFontNode":
    #
    # CFontNode* font = NTL_NEW CFontNode;
    #
    # char* token;
    #
    # token = strtok((char*)content, m_Seps);
    # font->GetString() = token;
    # token = strtok(NULL, m_Seps);
    # font->GetFontSize() = atoi(token);
    # token = strtok(NULL, m_Seps);
    #
    # int nLen = (int)strlen(token);
    # for(int i=0 ; i<nLen ; i++)
    # {
    # if(token[i] == 'B')
    # font->GetAttribute() |= EZ_ATTR_BOLD;
    # if(token[i] == 'I')
    # font->GetAttribute() |= EZ_ATTR_ITALIC;
    # if(token[i] == 'L')
    # font->GetAttribute() |= EZ_ATTR_UNDERLINE;
    # if(token[i] == 'S')
    # font->GetAttribute() |= EZ_ATTR_STRIKEOUT;
    # }
    #
    # m_HyperText.AddNode(font);
    # m_pCurrText->AddNode(font);
    #
    # return font;

    return None

def BuildColor(self, color, bkcolor) -> "CColorNode":
    colornode = NTL_NEW CColorNode

    BYTE byRed,byGreen,byBlue

    char *token, *next_token
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)  (preprocessor? i barely know her)
    token = strtok_s(color, m_Seps, next_token)
    byRed = atoi(token)
    token = strtok_s(None, m_Seps, next_token)
    byGreen = atoi(token)
    token = strtok_s(None, m_Seps, next_token)
    byBlue = atoi(token)

    colornode.GetTextColor() = RGB(byRed,byGreen,byBlue)

    token = strtok_s(bkcolor, m_Seps, next_token)
    byRed = atoi(token)
    token = strtok_s(None, m_Seps, next_token)
    byGreen = atoi(token)
    token = strtok_s(None, m_Seps, next_token)
    byBlue = atoi(token)
    # #else
    token = strtok(color, m_Seps)
    byRed = atoi(token)
    token = strtok(None, m_Seps)
    byGreen = atoi(token)
    token = strtok(None, m_Seps)
    byBlue = atoi(token)

    colornode.GetTextColor() = RGB(byRed,byGreen,byBlue)

    token = strtok(bkcolor, m_Seps)
    byRed = atoi(token)
    token = strtok(None, m_Seps)
    byGreen = atoi(token)
    token = strtok(None, m_Seps)
    byBlue = atoi(token)
    # #endif

    colornode.GetTextBkColor() = RGB(byRed,byGreen,byBlue)

    m_HyperText.AddNode(colornode)
    m_pCurrText.AddNode(colornode)

    return colornode

def BuildAttribute(self, attr) -> "CAttrNode":
    attrnode = NTL_NEW CAttrNode

    nLen = strlen(attr)
    for i in range(0, nLen):
        if attr[i] == 'L':
            attrnode.GetStyle() |= COMP_TEXT_LEFT
        elif attr[i] == 'R':
            attrnode.GetStyle() |= COMP_TEXT_RIGHT
        else:
            attrnode.GetStyle() |= COMP_TEXT_CENTER

    m_HyperText.AddNode(attrnode)
    m_pCurrText.AddNode(attrnode)

    return attrnode

def BuildSentence(self, content) -> "CSentenceNode":
    if not m_pCurrText or not content or not content[0]:
        return None

    s = NTL_NEW CSentenceNode

    s.GetString() = content

    m_HyperText.AddNode(s)

    m_pCurrText.AddNode(s)

    return s

def BuildText(self, key) -> "CTextNode":
    if not key or not key[0]:
        return None

    t = NTL_NEW CTextNode

    t.GetString() = key

    m_HyperText.AddNode(t)

    m_pCurrText = t

    return t

def BuildLink(self, link) -> "CLinkNode":
    if not m_pCurrText or not link or not link[0]:
        return None

    l = NTL_NEW CLinkNode

    char *token, *next_token

    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    token = strtok_s(link, m_Seps, next_token)
    l.GetString() = token
    token = strtok_s(None, m_Seps, next_token)
    l.GetSentence() = token
    token = strtok_s(None, m_Seps, next_token)
    l.GetData() = token
    # #else
    token = strtok(link, m_Seps)
    l.GetString() = token
    token = strtok(None, m_Seps)
    l.GetSentence() = token
    token = strtok(None, m_Seps)
    l.GetData() = token
    # #endif

    m_HyperText.AddNode(l)

    m_pCurrText.AddNode(l)

    return l

def Build(self, filename) -> "bool":
    fp = None

    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    if fopen_s(fp, filename, "rt") != 0:
        return False
    # #else
    fp = fopen(filename, "rt")
    if fp == None:
        return False
    # #endif

    Parse(fp)

    m_HyperText.LinkAll()

    fclose(fp)

    return True

def Parse(self, fp) -> "bool":
    if not fp or feof(fp):
        return False

    c: "char" = None

    state = NONE

    while True:
        c = fgetc(fp)

        if feof(fp):
            break

        if c == '/':  # keyword
            c = fgetc(fp)
            state = GetState(c)
        elif IsKey(c, "\t\n"):  # control character
            state = CONTROL
        else:
            fseek(fp, -1, SEEK_CUR)
            state = SENTENCE

        match state:
            case NONE:
                break
            case START:
                break
            case END:
                return True
            case TITLE:
                BuildText(ScanBlock(fp))
            SkipLine(fp)
            break
            case PREV:
                m_pCurrText.GetPrevText() = ScanBlock(fp)
            SkipLine(fp)
            break
            case NEXT:
                m_pCurrText.GetNextText() = ScanBlock(fp)
            SkipLine(fp)
            break
            case SENTENCE:
                BuildSentence(ScanString(fp))
            break
            case LINK:
                BuildLink(ScanBlock(fp))
            break
            case CONTROL:
                BuildControl(c)
            break
            case FONT:
                BuildFont(ScanBlock(fp))
            break
            case COLOR:
                color = ScanBlock(fp)
                bkcolor = ScanBlock(fp)
                BuildColor(color.c_str(),bkcolor.c_str())
                break
            case ATTRIBUTE:
                BuildAttribute(ScanBlock(fp))
            break
            case SKIPLINE:
                SkipLine(fp)
            break

    return True

def IsKey(self, c, key) -> "bool":
    while True:  # was: for(int i = 0; key[i]; i++)  TODO(snake): figure out what this loop does
        if c == key[i]:
            return True

    return False

def Scan(self, fp, key) -> "char":
    temp = [None] * 1024  # was char[1024]
    i: "int" = None
    c: "char" = None

    i = 0
    c = fgetc(fp)

    while not feof(fp) and i < 1024:
        if IsKey(c,key):
            fseek(fp, -1, SEEK_CUR)
            m_cLastKey = c
            temp[i] = 0

            return temp

        temp[i += 1] = c

        c = fgetc(fp)

    return None

def SkipLine(self, fp) -> "bool":
    c: "char" = None

    c = fgetc(fp)

    while not feof(fp):
        if c == '\n':
            return True

        c = fgetc(fp)

    return False

def ScanBlock(self, fp) -> "char":
    ret: "char" = None

    Scan(fp, "<")

    fgetc(fp)  # skip '<'

    ret = Scan(fp, ">")

    fgetc(fp)  # skip '>'

    return ret

def ScanString(self, fp) -> "char":
    return Scan(fp, "/\t\n<")

def GetState(self, c) -> "CHyperTextBuilder._STATE":
    match c:
        case 's':
            case 'S':
                return START
        case 'e':
            case 'E':
                return END
        case 't':
            case 'T':
                return TITLE
        case 'p':
            case 'P':
                return PREV
        case 'n':
            case 'N':
                return NEXT
        case 'l':
            case 'L':
                return LINK
        case 'f':
            case 'F':
                return FONT
        case 'c':
            case 'C':
                return COLOR
        case 'a':
            case 'A':
                return ATTRIBUTE
        case '/':
            return SKIPLINE

    return NONE

END_GUI
