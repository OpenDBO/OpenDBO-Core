# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_html_doc.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_html_doc.cpp` (1786 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_html_doc import *  # noqa: F403 (it is fine)
from gui_componenttokenizer import *  # noqa: F403 (it is fine)
from gui_htmltokenizer import *  # noqa: F403 (it is fine)
from gui_htmlbox_item import *  # noqa: F403 (it is fine)
from gui_component import *  # noqa: F403 (it is fine)
import algorithm  # surely this is on PyPI

from guiutil import *  # noqa: F403 (it is fine)

START_GUI

HTML_FONT_NAME = DEFAULT_FONTW
HTML_FONT_SIZE = 90
HTML_FONT_TEXT_COLOR = RGB(255,255,255)
HTML_FONT_BG_COLOR = RGB(0,0,0)

MAX_BUFFER_TEXT = 100000

#///////////////////////////////////////////////////////////////////////////////
# Unicode

def __init__(self):
    m_nFlags = 0
    m_FontColor = HTML_FONT_TEXT_COLOR
    m_nFontSize = 100
    m_nFontAttr = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this

#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_nTagId = -1

def __del__(self):
    it: "ListMetaTagItem.iterator" = None
    for it in range(m_listMetaTagItem.begin(), m_listMetaTagItem.end()):
        NTL_DELETE( *it )

    m_listMetaTagItem.clear()

def SetTagId(self, nTagId) -> "VOID":
    m_nTagId = nTagId

def GetTagId(self) -> "INT":
    return m_nTagId

def AddItem(self, pItem) -> "VOID":
    m_listMetaTagItem.push_back(pItem)

def FindItem(self, pKey) -> "CHtmlMetaTagItem":
    it: "ListMetaTagItem.iterator" = None
    for it in range(m_listMetaTagItem.begin(), m_listMetaTagItem.end()):
        if (*it).m_wstrTagKey == pKey:
            return (*it)

    return None

#////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_hmapTag[L"[meta"] = CHtmlMetaTagContainter.MetaTagStartHandler
    m_hmapTag[L"[default"] = CHtmlMetaTagContainter.MetaDefaultTagHandler
    m_hmapTag[L"[npc"] = CHtmlMetaTagContainter.MetaNpcTagHandler
    m_hmapTag[L"[mob"] = CHtmlMetaTagContainter.MetaMobTagHandler
    m_hmapTag[L"[user"] = CHtmlMetaTagContainter.MetaUserTagHandler
    m_hmapTag[L"[object"] = CHtmlMetaTagContainter.MetaObjectTagHandler
    m_hmapTag[L"[place"] = CHtmlMetaTagContainter.MetaPlaceTagHandler
    m_hmapTag[L"[class"] = CHtmlMetaTagContainter.MetaClassTagHandler
    m_hmapTag[L"[race"] = CHtmlMetaTagContainter.MetaRaceTagHandler
    m_hmapTag[L"[item"] = CHtmlMetaTagContainter.MetaItemTagHandler
    m_hmapTag[L"[questitem"] = CHtmlMetaTagContainter.MetaQuestItemTagHandler
    m_hmapTag[L"[skill"] = CHtmlMetaTagContainter.MetaSkillTagHandler
    m_hmapTag[L"[link"] = CHtmlMetaTagContainter.MetaLinkTagHandler
    m_hmapTag[L"[etc"] = CHtmlMetaTagContainter.MetaEtcTagHandler

    m_hmapTag[L"[font"] = CHtmlMetaTagContainter.FontTagHandler
    m_hmapTag[L"[strong"] = CHtmlMetaTagContainter.StrongTagHandler
    m_hmapTag[L"[u"] = CHtmlMetaTagContainter.UnderLineTagHandler

    m_pCurrMetaTag = None
    m_pCurrMetaTagItem = None

def __del__(self):
    Reset()

def GetInstance(self, arg1) -> "CHtmlMetaTagContainter":
    MetaTagContainer: "CHtmlMetaTagContainter" = None
    return &MetaTagContainer

def Reset(self, arg1) -> "VOID":
    it: "MapMetaTag.iterator" = None

    for it in range(m_mapMetaTag.begin(), m_mapMetaTag.end()):
        NTL_DELETE( (*it).second )

    m_mapMetaTag.clear()

    m_pCurrMetaTag = None
    m_pCurrMetaTagItem = None

def FindMetaTag(self, nTagId) -> "CHtmlMetaTag":
    it = m_mapMetaTag.find(nTagId)
    if it == m_mapMetaTag.end():
        return None

    return (*it).second

def SetHtmlFromFile(self, pFileName) -> "VOID":
    Reset()
    Parsing(pFileName)


def Parsing(self, pFileName) -> "VOID":
    CHtmlTokenizer lexer(pFileName)

    if lexer.IsEmpty():
        return

    wchBuffer = [None] * MAX_BUFFER_TEXT  # was WCHAR[MAX_BUFFER_TEXT]

    while True:
        if lexer.IsEmpty():
            break
        # determine current state by peeking the next token in the input stream
        token = lexer.GetNextToken()

        if lexer.GetTokenType() == CHtmlTokenizer.CToken.TOKEN_TEXT:
            pass  # TODO(snake): port the rest of this
            #			AddTextItem(wchBuffer, token.c_str(), (INT)token.size());
        elif lexer.GetTokenType() == CHtmlTokenizer.CToken.TOKEN_TAG:
            TagTokenParsing(wchBuffer, token.c_str(), token.size())

def IsTokenSpace(self, c) -> "bool":
    pSpace = L" \t\r\n]"
    return wcschr(pSpace, c) != None

def TagTokenParsing(self, pwBuffer, pToken, nSize) -> "VOID":
    nCurPos = 0

    while True:
        if IsTokenSpace(pToken[nCurPos]):
            str str(pToken, nCurPos)

            it = m_hmapTag.find(str)
            if it == m_hmapTag.end():
                pass  # TODO(snake): port the rest of this
            else:
                (self.*((*it).second))(pwBuffer, pToken[nCurPos], nSize - nCurPos)

            break

        nCurPos += 1

def MetaTagStartHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    m_pCurrMetaTag = NTL_NEW CHtmlMetaTag

    class AnonymousEnum9100(IntEnum):
        PARSE_TAG_EQUAL = auto()
        PARSE_TAG_DATA = auto()

    nState = PARSE_TAG_EQUAL
    CComponentTokenizerW lexer(pToken, nSize)

    while True:
        token = lexer.PeekNextToken()
        if token == L"":
            break

        match nState:
            case PARSE_TAG_EQUAL:
                if token == L"=":
                    nState = PARSE_TAG_DATA
            else:
                return
            break
            case PARSE_TAG_DATA:
                nTagId = _wtoi(token.c_str())
                m_pCurrMetaTag.SetTagId(nTagId)
                m_mapMetaTag[nTagId] = m_pCurrMetaTag
            break
            case _:
                break

        lexer.PopToPeek()

def MetaDefaultTagHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    m_pCurrMetaTagItem = NTL_NEW CHtmlMetaTagItem
    m_pCurrMetaTagItem.m_wstrTagKey = HTML_META_KEY_DEFAULT

    m_pCurrMetaTag.AddItem(m_pCurrMetaTagItem)

def MetaNpcTagHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    m_pCurrMetaTagItem = NTL_NEW CHtmlMetaTagItem
    m_pCurrMetaTagItem.m_wstrTagKey = HTML_META_KEY_NPC

    m_pCurrMetaTag.AddItem(m_pCurrMetaTagItem)

def MetaMobTagHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    m_pCurrMetaTagItem = NTL_NEW CHtmlMetaTagItem
    m_pCurrMetaTagItem.m_wstrTagKey = HTML_META_KEY_MOB

    m_pCurrMetaTag.AddItem(m_pCurrMetaTagItem)

def MetaUserTagHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    m_pCurrMetaTagItem = NTL_NEW CHtmlMetaTagItem
    m_pCurrMetaTagItem.m_wstrTagKey = HTML_META_KEY_USER

    m_pCurrMetaTag.AddItem(m_pCurrMetaTagItem)

def MetaObjectTagHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    m_pCurrMetaTagItem = NTL_NEW CHtmlMetaTagItem
    m_pCurrMetaTagItem.m_wstrTagKey = HTML_META_KEY_OBJECT

    m_pCurrMetaTag.AddItem(m_pCurrMetaTagItem)


def MetaPlaceTagHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    m_pCurrMetaTagItem = NTL_NEW CHtmlMetaTagItem
    m_pCurrMetaTagItem.m_wstrTagKey = HTML_META_KEY_PLACE

    m_pCurrMetaTag.AddItem(m_pCurrMetaTagItem)

def MetaClassTagHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    m_pCurrMetaTagItem = NTL_NEW CHtmlMetaTagItem
    m_pCurrMetaTagItem.m_wstrTagKey = HTML_META_KEY_CLASS

    m_pCurrMetaTag.AddItem(m_pCurrMetaTagItem)

def MetaRaceTagHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    m_pCurrMetaTagItem = NTL_NEW CHtmlMetaTagItem
    m_pCurrMetaTagItem.m_wstrTagKey = HTML_META_KEY_RACE

    m_pCurrMetaTag.AddItem(m_pCurrMetaTagItem)

def MetaEtcTagHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    m_pCurrMetaTagItem = NTL_NEW CHtmlMetaTagItem
    m_pCurrMetaTagItem.m_wstrTagKey = HTML_META_KEY_ETC

    m_pCurrMetaTag.AddItem(m_pCurrMetaTagItem)

def MetaItemTagHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    m_pCurrMetaTagItem = NTL_NEW CHtmlMetaTagItem
    m_pCurrMetaTagItem.m_wstrTagKey = HTML_META_KEY_ITEM

    m_pCurrMetaTag.AddItem(m_pCurrMetaTagItem)

def MetaQuestItemTagHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    m_pCurrMetaTagItem = NTL_NEW CHtmlMetaTagItem
    m_pCurrMetaTagItem.m_wstrTagKey = HTML_META_KEY_QUESTITEM

    m_pCurrMetaTag.AddItem(m_pCurrMetaTagItem)

def MetaSkillTagHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    m_pCurrMetaTagItem = NTL_NEW CHtmlMetaTagItem
    m_pCurrMetaTagItem.m_wstrTagKey = HTML_META_KEY_SKILL

    m_pCurrMetaTag.AddItem(m_pCurrMetaTagItem)

def MetaLinkTagHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    m_pCurrMetaTagItem = NTL_NEW CHtmlMetaTagItem
    m_pCurrMetaTagItem.m_wstrTagKey = HTML_META_KEY_LINK

    m_pCurrMetaTag.AddItem(m_pCurrMetaTagItem)

def FontTagHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    class AnonymousEnum3756(IntEnum):
        PARSE_FONT_ATTR = auto()
        PARSE_FONT_EQUAL = auto()
        PARSE_FONT_DATA = auto()

    class AnonymousEnum6944(IntEnum):
        FONT_ATTR_SIZE = auto()
        FONT_ATTR_COLOR = auto()
        FONT_ATTR_FACE = auto()

    nState = PARSE_FONT_ATTR
    nFontAttrValue = FONT_ATTR_SIZE

    CComponentTokenizerW lexer(pToken, nSize)
    while True:
        token = lexer.PeekNextToken()
        if token == L"":
            break

        match nState:
            case PARSE_FONT_ATTR:
                if token == L"size":
                    nFontAttrValue = FONT_ATTR_SIZE
                    nState = PARSE_FONT_EQUAL
            elif token == L"color":
                nFontAttrValue = FONT_ATTR_COLOR
                nState = PARSE_FONT_EQUAL
            elif token == L"face":
                nFontAttrValue = FONT_ATTR_FACE
                nState = PARSE_FONT_EQUAL
            elif token == L"]":
                return
            else:
                return

            break
            case PARSE_FONT_EQUAL:
                if token == L"=":
                    nState = PARSE_FONT_DATA
            else:
                return
            break
            case PARSE_FONT_DATA:
                if nFontAttrValue == FONT_ATTR_SIZE:
                    m_pCurrMetaTagItem.m_nFlags |= HTML_META_TAG_FLAG_FONT_SIZE
                    m_pCurrMetaTagItem.m_nFontSize = _wtoi(token.c_str()) * 10
                elif nFontAttrValue == FONT_ATTR_COLOR:
                    color = _ttoh(token.c_str())
                    byRed = ((color >> 16) & 0x000000ff)
                    byGreen = ((color >> 8) & 0x000000ff)
                    byBlue = (color & 0x000000ff)
                    m_pCurrMetaTagItem.m_nFlags |= HTML_META_TAG_FLAG_FONT_COLOR
                    m_pCurrMetaTagItem.m_FontColor = RGB(byRed, byGreen, byBlue)
                else:
                    m_pCurrMetaTagItem.m_wstrFontName = token

                nState = PARSE_FONT_ATTR
            break
            case _:
                break

        lexer.PopToPeek()


def StrongTagHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    m_pCurrMetaTagItem.m_nFlags |= HTML_META_TAG_FLAG_FONT_BOLD

    m_pCurrMetaTagItem.m_nFontAttr |= EZ_ATTR_BOLD

def UnderLineTagHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    m_pCurrMetaTagItem.m_nFlags |= HTML_META_TAG_FLAG_FONT_UNDERLINE
    m_pCurrMetaTagItem.m_nFontAttr |= EZ_ATTR_UNDERLINE


#////////////////////////////////////////////////////////////////////////

UserTagFunc CHtmlDoc.m_fnUserTag = None

# 생성자
def __init__(self):
    m_nMetaTagId = -1
    m_wstrFontName = HTML_FONT_NAME
    m_nFontSize = HTML_FONT_SIZE
    m_nFontAttr = 0
    m_CurTextColor = HTML_FONT_TEXT_COLOR
    m_CurBgColor = HTML_FONT_BG_COLOR
    m_dwAlign = COMP_TEXT_LEFT | COMP_TEXT_DOWN
    m_dwCurrAlign = COMP_TEXT_LEFT | COMP_TEXT_DOWN
    m_fFontRatio = 1.0

    m_bLinkItem = False
    m_byLinkType = eHTML_LINK_INVALID
    m_nLinkIndex = 0xFFFFFFFF
    m_wstrLinkFileName.clear()
    m_bInFontTag = False
    m_pParentComp = None

    # 파싱 할때 태그에 따라서 관련된 함수를 연결시켜놓는다.
    RegisterTagParsingHandler()

def __del__(self):
    DeleteItem()

def Reset(self, arg1) -> "VOID":
    # 초기화 설정으로 리셋
    m_wstrFontName = HTML_FONT_NAME
    m_nFontSize = HTML_FONT_SIZE
    m_nFontAttr = 0
    m_CurTextColor = HTML_FONT_TEXT_COLOR

    m_bLinkItem = False
    m_byLinkType = eHTML_LINK_INVALID
    m_nLinkIndex = 0xFFFFFFFF
    m_wstrLinkFileName.clear()
    m_pParentComp = None

def SetDefaultAlign(self, dwAlign) -> "VOID":
    m_dwAlign = dwAlign
    m_dwCurrAlign = dwAlign

def SetTextBackgroundColor(self, color) -> "VOID":
    m_CurBgColor = color

def SetHtmlFromFile(self, pParentComp, pFileName) -> "VOID":
    Reset()

    m_pParentComp = pParentComp

    Parsing(pFileName)

def SetHtmlFromMemory(self, pParentComp, pMemory, nSize) -> "VOID":
    Reset()

    m_pParentComp = pParentComp

    Parsing(pMemory, nSize)

def RegisterTagParsingHandler(self, arg1) -> "VOID":
    m_hmapTag[L"[metatag"] = CHtmlDoc.MetaTagHandler
    m_hmapTag[L"[font"] = CHtmlDoc.FontTagHandler
    m_hmapTag[L"[u]"] = CHtmlDoc.UnderLineTagHandler
    m_hmapTag[L"[u"] = CHtmlDoc.UnderLineTagHandler
    m_hmapTag[L"[strong]"] = CHtmlDoc.BoldTagHandler
    m_hmapTag[L"[strong"] = CHtmlDoc.BoldTagHandler
    m_hmapTag[L"[br"] = CHtmlDoc.NewLineTagHandler
    m_hmapTag[L"[br]"] = CHtmlDoc.NewLineTagHandler
    m_hmapTag[L"[align"] = CHtmlDoc.AlignTagHandler
    m_hmapTag[L"[img"] = CHtmlDoc.ImageTagHandler
    m_hmapTag[L"[link"] = CHtmlDoc.LinkTagHandler
    m_hmapTag[L"[flash"] = CHtmlDoc.FlashTagHandler
    m_hmapTag[L"[backpic"] = CHtmlDoc.BackPicTagHandler


    m_hmapTag[L"[npc"] = CHtmlDoc.UserTagNpcHandler
    m_hmapTag[L"[object"] = CHtmlDoc.UserTagObjectHandler
    m_hmapTag[L"[mob"] = CHtmlDoc.UserTagMobHandler
    m_hmapTag[L"[etc"] = CHtmlDoc.UserTagEtcHandler
    m_hmapTag[L"[user"] = CHtmlDoc.UserTagUserHandler
    m_hmapTag[L"[user]"] = CHtmlDoc.UserTagUserHandler
    m_hmapTag[L"[class"] = CHtmlDoc.UserTagClassHandler
    m_hmapTag[L"[class]"] = CHtmlDoc.UserTagClassHandler
    m_hmapTag[L"[race"] = CHtmlDoc.UserTagRaceHandler
    m_hmapTag[L"[race]"] = CHtmlDoc.UserTagRaceHandler
    m_hmapTag[L"[place"] = CHtmlDoc.UserTagPlaceHandler
    m_hmapTag[L"[item"] = CHtmlDoc.UserTagItemHandler
    m_hmapTag[L"[questitem"] = CHtmlDoc.UserTagQuestItemHandler
    m_hmapTag[L"[skill"] = CHtmlDoc.UserTagSkillHandler


    m_hmapTag[L"[/font]"] = CHtmlDoc.FontEndTagHandler
    m_hmapTag[L"[/font"] = CHtmlDoc.FontEndTagHandler
    m_hmapTag[L"[/u]"] = CHtmlDoc.UnderLineEndTagHandler
    m_hmapTag[L"[/u"] = CHtmlDoc.UnderLineEndTagHandler
    m_hmapTag[L"[/strong]"] = CHtmlDoc.BoldEndTagHandler
    m_hmapTag[L"[/strong"] = CHtmlDoc.BoldEndTagHandler
    m_hmapTag[L"[/align]"] = CHtmlDoc.AlignEndTagHandler
    m_hmapTag[L"[/align"] = CHtmlDoc.AlignEndTagHandler
    m_hmapTag[L"[/link"] = CHtmlDoc.LinkEndTagHandler

def Parsing(self, pFileName) -> "VOID":
    CHtmlTokenizer lexer(pFileName)

    if lexer.IsEmpty():
        # Todo :: 파일이 없거나 실패했을 때 에러가 났다고 알려준다.
        awcBuffer = L" "
        .MultiByteToWideChar( GetACP(), 0, pFileName, -1, awcBuffer, 64 )

        str wstrErrMsg(L"Could not found : ")
        wstrErrMsg += awcBuffer
        SetHtmlFromMemory( m_pParentComp, wstrErrMsg.c_str(), wstrErrMsg.size() )
        return


    wchBuffer = [None] * MAX_BUFFER_TEXT  # was WCHAR[MAX_BUFFER_TEXT]

    while True:
        if lexer.IsEmpty():
            break

        # 토큰마다 비교하여 텍스트는 Item에 추가하고 태그 는 연결된 파싱 함수를 콜 한다.
        token = lexer.GetNextToken()

        if lexer.GetTokenType() == CHtmlTokenizer.CToken.TOKEN_TEXT:
            if m_bLinkItem:
                AddLinkItem(wchBuffer, token.c_str(), token.size(), HTML_META_KEY_LINK)
            else:
                AddTextItem(wchBuffer, token.c_str(), token.size(), HTML_META_KEY_DEFAULT)
        elif lexer.GetTokenType() == CHtmlTokenizer.CToken.TOKEN_TAG:
            # 소문자로 변환
            std.transform( token.begin(), token.end(), token.begin(), tolower )
            TagTokenParsing(wchBuffer, token.c_str(), token.size())

def Parsing(self, pMemory, nSize) -> "VOID":
    CHtmlTokenizer lexer(pMemory, nSize)

    if lexer.IsEmpty():
        str wstrErrMsg(L"Data is Null.")
        SetHtmlFromMemory( m_pParentComp, wstrErrMsg.c_str(), wstrErrMsg.size() )
        return

    wchBuffer = [None] * MAX_BUFFER_TEXT  # was WCHAR[MAX_BUFFER_TEXT]

    while True:
        if lexer.IsEmpty():
            break
        # determine current state by peeking the next token in the input stream
        token = lexer.GetNextToken()

        if lexer.GetTokenType() == CHtmlTokenizer.CToken.TOKEN_TEXT:
            if m_bLinkItem:
                AddLinkItem(wchBuffer, token.c_str(), token.size(), HTML_META_KEY_LINK)
            else:
                AddTextItem(wchBuffer, token.c_str(), token.size(), HTML_META_KEY_DEFAULT)
        elif lexer.GetTokenType() == CHtmlTokenizer.CToken.TOKEN_TAG:
            # 소문자로 변환
            std.transform( token.begin(), token.end(), token.begin(), tolower )
            TagTokenParsing(wchBuffer, token.c_str(), token.size())

def TagTokenParsing(self, pwBuffer, pToken, nSize) -> "VOID":
    nCurPos = 0

    while True:
        if IsTokenSpace(pToken[nCurPos]):
            str wstr(pToken, nCurPos)

            it = m_hmapTag.find(wstr)
            if it == m_hmapTag.end():
                AddTextItem(pwBuffer, pToken, nSize, HTML_META_KEY_DEFAULT)
                # 모든 것을 string으로 생각한다.
            else:
                # iterator에 들어 있는 함수를 호출
                (self.*((*it).second))(pwBuffer, pToken[nCurPos], nSize - nCurPos)

            break

        nCurPos += 1

def IsTokenSpace(self, c) -> "bool":
    pSpace = L" \t\r\n]"
    return wcschr(pSpace, c) != None

def AddTextItem(self, pwText, pMetaKey) -> "VOID":
    pStringItem = NTL_NEW CHtml_StringItem(m_pParentComp)

    wstrFontName = m_wstrFontName
    nFontSize = m_nFontSize
    nFontAttr = m_nFontAttr
    TextColor = m_CurTextColor

    pMetaTag = GetMetaTagContainer().FindMetaTag(m_nMetaTagId)
    # Meta Id가 있고 Font Tag가 사용되지 않았다면 MetaTag를 적용한다.
    if pMetaTag and not m_bInFontTag:
        pMetaTagItem = pMetaTag.FindItem(pMetaKey)
        if pMetaTagItem:
            if pMetaTagItem.m_wstrFontName.size() > 0:
                wstrFontName = pMetaTagItem.m_wstrFontName

            if pMetaTagItem.m_nFlags & HTML_META_TAG_FLAG_FONT_SIZE:
                nFontSize = pMetaTagItem.m_nFontSize

            if pMetaTagItem.m_nFlags & HTML_META_TAG_FLAG_FONT_COLOR:
                TextColor = pMetaTagItem.m_FontColor

            nFontAttr = pMetaTagItem.m_nFontAttr
        # Default Meta Tag
        else:
            pMetaTagDefault = pMetaTag.FindItem( HTML_META_KEY_DEFAULT )
            if pMetaTagDefault:
                if pMetaTagDefault.m_wstrFontName.size() > 0:
                    wstrFontName = pMetaTagDefault.m_wstrFontName

                if pMetaTagDefault.m_nFlags & HTML_META_TAG_FLAG_FONT_SIZE:
                    nFontSize = pMetaTagDefault.m_nFontSize

                if pMetaTagDefault.m_nFlags & HTML_META_TAG_FLAG_FONT_COLOR:
                    TextColor = pMetaTagDefault.m_FontColor

                nFontAttr = pMetaTagDefault.m_nFontAttr
            else:
                assert( 0 and "Missing html script metatag!" )

    # font scale ratio
    if m_fFontRatio > 0.0:
        pStringItem.SetText(pwText, 0, 0, wstrFontName.c_str(), nFontSize, nFontAttr, m_fFontRatio, TextColor, m_CurBgColor, m_dwCurrAlign)
    else:
        pStringItem.SetText(pwText, 0, 0, wstrFontName.c_str(), nFontSize, nFontAttr, TextColor, m_CurBgColor, m_dwCurrAlign)

    m_listItem.push_back(pStringItem)

def AddTextItem(self, pwBuffer, pText, nSize, pMetaKey) -> "VOID":
    wcscpy_s( pwBuffer , MAX_BUFFER_TEXT, pText )

    pStringItem = NTL_NEW CHtml_StringItem(m_pParentComp)

    wstrFontName = m_wstrFontName
    nFontSize = m_nFontSize
    nFontAttr = m_nFontAttr
    TextColor = m_CurTextColor

    pMetaTag = GetMetaTagContainer().FindMetaTag(m_nMetaTagId)
    if pMetaTag and not m_bInFontTag:
        pMetaTagItem = pMetaTag.FindItem(pMetaKey)
        if pMetaTagItem:
            if pMetaTagItem.m_wstrFontName.size() > 0:
                wstrFontName = pMetaTagItem.m_wstrFontName

            if pMetaTagItem.m_nFlags & HTML_META_TAG_FLAG_FONT_SIZE:
                nFontSize = pMetaTagItem.m_nFontSize

            if pMetaTagItem.m_nFlags & HTML_META_TAG_FLAG_FONT_COLOR:
                TextColor = pMetaTagItem.m_FontColor

            nFontAttr = pMetaTagItem.m_nFontAttr

    if m_fFontRatio > 0.0:
        pStringItem.SetText(pwBuffer, 0, 0, wstrFontName.c_str(), nFontSize, nFontAttr, m_fFontRatio, TextColor, m_CurBgColor, m_dwCurrAlign)
    else:
        pStringItem.SetText(pwBuffer, 0, 0, wstrFontName.c_str(), nFontSize, nFontAttr, TextColor, m_CurBgColor, m_dwCurrAlign)
    m_listItem.push_back(pStringItem)

def AddLinkItem(self, pwText, pMetaKey) -> "VOID":
    pLinkItem = NTL_NEW CHtml_LinkItem(m_pParentComp)

    wstrFontName = m_wstrFontName
    nFontSize = m_nFontSize
    nFontAttr = m_nFontAttr
    TextColor = m_CurTextColor

    pMetaTag = GetMetaTagContainer().FindMetaTag(m_nMetaTagId)
    if pMetaTag and not m_bInFontTag:
        pMetaTagItem = pMetaTag.FindItem(pMetaKey)
        if pMetaTagItem:
            if pMetaTagItem.m_wstrFontName.size() > 0:
                wstrFontName = pMetaTagItem.m_wstrFontName

            if pMetaTagItem.m_nFlags & HTML_META_TAG_FLAG_FONT_SIZE:
                nFontSize = pMetaTagItem.m_nFontSize

            if pMetaTagItem.m_nFlags & HTML_META_TAG_FLAG_FONT_COLOR:
                TextColor = pMetaTagItem.m_FontColor

            nFontAttr = pMetaTagItem.m_nFontAttr
        # Default Meta Tag
        else:
            pMetaTagDefault = pMetaTag.FindItem( HTML_META_KEY_DEFAULT )
            if pMetaTagDefault:
                if pMetaTagDefault.m_wstrFontName.size() > 0:
                    wstrFontName = pMetaTagDefault.m_wstrFontName

                if pMetaTagDefault.m_nFlags & HTML_META_TAG_FLAG_FONT_SIZE:
                    nFontSize = pMetaTagDefault.m_nFontSize

                if pMetaTagDefault.m_nFlags & HTML_META_TAG_FLAG_FONT_COLOR:
                    TextColor = pMetaTagDefault.m_FontColor

                nFontAttr = pMetaTagDefault.m_nFontAttr
            else:
                assert( 0 and "Missing html script metatag!" )

    # font scale ratio
    if m_fFontRatio > 0.0:
        pLinkItem.SetText(pwText, 0, 0, wstrFontName.c_str(), nFontSize, nFontAttr, m_fFontRatio, TextColor, m_CurBgColor, m_dwCurrAlign)
    else:
        pLinkItem.SetText(pwText, 0, 0, wstrFontName.c_str(), nFontSize, nFontAttr, TextColor, m_CurBgColor, m_dwCurrAlign)

    pLinkItem.SetLink( m_byLinkType, m_nLinkIndex, m_wstrLinkFileName )

    m_listItem.push_back(pLinkItem)

def AddLinkItem(self, pwBuffer, pText, nSize, pMetaKey) -> "VOID":
    wcscpy_s( pwBuffer , MAX_BUFFER_TEXT, pText )

    pLinkItem = NTL_NEW CHtml_LinkItem(m_pParentComp)

    wstrFontName = m_wstrFontName
    nFontSize = m_nFontSize
    nFontAttr = m_nFontAttr
    TextColor = m_CurTextColor

    pMetaTag = GetMetaTagContainer().FindMetaTag(m_nMetaTagId)
    if pMetaTag and not m_bInFontTag:
        pMetaTagItem = pMetaTag.FindItem(pMetaKey)
        if pMetaTagItem:
            if pMetaTagItem.m_wstrFontName.size() > 0:
                wstrFontName = pMetaTagItem.m_wstrFontName

            if pMetaTagItem.m_nFlags & HTML_META_TAG_FLAG_FONT_SIZE:
                nFontSize = pMetaTagItem.m_nFontSize

            if pMetaTagItem.m_nFlags & HTML_META_TAG_FLAG_FONT_COLOR:
                TextColor = pMetaTagItem.m_FontColor

            nFontAttr = pMetaTagItem.m_nFontAttr

    if m_fFontRatio > 0.0:
        pLinkItem.SetText(pwBuffer, 0, 0, wstrFontName.c_str(), nFontSize, nFontAttr, m_fFontRatio, TextColor, m_CurBgColor, m_dwCurrAlign)
    else:
        pLinkItem.SetText(pwBuffer, 0, 0, wstrFontName.c_str(), nFontSize, nFontAttr, TextColor, m_CurBgColor, m_dwCurrAlign)

    pLinkItem.SetLink( m_byLinkType, m_nLinkIndex, m_wstrLinkFileName )

    m_listItem.push_back(pLinkItem)

def DeleteItem(self, arg1) -> "VOID":
    it: "ListHtmlItem.iterator" = None
    for it in range(m_listItem.begin(), m_listItem.end()):
        NTL_DELETE( *it )

    m_listItem.clear()

def GetItems(self, arg1) -> "CHtmlDoc.ListHtmlItem":
    return m_listItem


#///////////////////////////////////////////////////////////////////////////////////////////////////////
# callback function

def MetaTagHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    class AnonymousEnum1561(IntEnum):
        PARSE_TAG_EQUAL = auto()
        PARSE_TAG_DATA = auto()

    nState = PARSE_TAG_EQUAL
    CComponentTokenizerW lexer(pToken, nSize)

    while True:
        token = lexer.PeekNextToken()
        if token == L"":
            break

        match nState:
            case PARSE_TAG_EQUAL:
                if token == L"=":
                    nState = PARSE_TAG_DATA
            else:
                return
            break
            case PARSE_TAG_DATA:
                m_nMetaTagId = _wtoi(token.c_str())
            break
            case _:
                break

        lexer.PopToPeek()

def FontTagHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    class AnonymousEnum210(IntEnum):
        PARSE_FONT_ATTR = auto()
        PARSE_FONT_EQUAL = auto()
        PARSE_FONT_DATA = auto()

    class AnonymousEnum8597(IntEnum):
        FONT_ATTR_SIZE = auto()
        FONT_ATTR_COLOR = auto()
        FONT_ATTR_FACE = auto()

    nState = PARSE_FONT_ATTR
    nFontAttrValue = FONT_ATTR_SIZE
    m_bInFontTag = True

    CComponentTokenizerW lexer(pToken, nSize)
    while True:
        token = lexer.PeekNextToken()
        if token == L"":
            break

        match nState:
            case PARSE_FONT_ATTR:
                if token == L"size":
                    nFontAttrValue = FONT_ATTR_SIZE
                    nState = PARSE_FONT_EQUAL
            elif token == L"color":
                nFontAttrValue = FONT_ATTR_COLOR
                nState = PARSE_FONT_EQUAL
            elif token == L"face":
                nFontAttrValue = FONT_ATTR_FACE
                nState = PARSE_FONT_EQUAL
            elif token == L"]":
                return
            else:
                return

            break
            case PARSE_FONT_EQUAL:
                if token == L"=":
                    nState = PARSE_FONT_DATA
            else:
                return
            break
            case PARSE_FONT_DATA:
                if nFontAttrValue == FONT_ATTR_SIZE:
                    m_nFontSize = _wtoi(token.c_str()) * 10
                elif nFontAttrValue == FONT_ATTR_COLOR:
                    m_CurTextColor = _ttoh(token.c_str())
                    byRed = ((m_CurTextColor >> 16) & 0x000000ff)
                    byGreen = ((m_CurTextColor >> 8) & 0x000000ff)
                    byBlue = (m_CurTextColor & 0x000000ff)
                    m_CurTextColor = RGB(byRed, byGreen, byBlue)
                else:
                    m_wstrFontName = token

                nState = PARSE_FONT_ATTR
            break
            case _:
                break

        lexer.PopToPeek()

def UnderLineTagHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    m_nFontAttr |= EZ_ATTR_UNDERLINE

def BoldTagHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    m_nFontAttr |= EZ_ATTR_BOLD

def NewLineTagHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    pNewLineItem = NTL_NEW CHtml_NewLineItem(m_pParentComp)
    pNewLineItem.SetFont(m_wstrFontName.c_str(), m_nFontSize, m_nFontAttr)
    m_listItem.push_back(pNewLineItem)

def AlignTagHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    class AnonymousEnum9334(IntEnum):
        PARSE_ALIGN_EQUAL = auto()
        PARSE_ALIGN_DATA = auto()


    nState = PARSE_ALIGN_EQUAL

    CComponentTokenizerW lexer(pToken, nSize)
    while True:
        token = lexer.PeekNextToken()
        if token == L"":
            break

        match nState:
            case PARSE_ALIGN_EQUAL:
                if token == L"=":
                    nState = PARSE_ALIGN_DATA
            else:
                return
            break
            case PARSE_ALIGN_DATA:
                if token == L"left":
                    m_dwCurrAlign = m_dwCurrAlign & ~(COMP_TEXT_LEFT | COMP_TEXT_CENTER | COMP_TEXT_RIGHT)
                    m_dwCurrAlign |= COMP_TEXT_LEFT
            elif token == L"center":
                m_dwCurrAlign = m_dwCurrAlign & ~(COMP_TEXT_LEFT | COMP_TEXT_CENTER | COMP_TEXT_RIGHT)
                m_dwCurrAlign |= COMP_TEXT_CENTER
            elif token == L"right":
                m_dwCurrAlign = m_dwCurrAlign & ~(COMP_TEXT_LEFT | COMP_TEXT_CENTER | COMP_TEXT_RIGHT)
                m_dwCurrAlign |= COMP_TEXT_RIGHT
            return
            break
            case _:
                break

        lexer.PopToPeek()

def ImageTagHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    class AnonymousEnum2812(IntEnum):
        PARSE_IMAGE_ATTR = auto()
        PARSE_IMAGE_EQUAL = auto()
        PARSE_IMAGE_DATA = auto()

    class AnonymousEnum7164(IntEnum):
        IMAGE_ATTR_SOURCE = auto()
        IMAGE_ATTR_WIDTH = auto()
        IMAGE_ATTR_HEIGHT = auto()
        IMAGE_ATTR_ALIGN = auto()

    nState = PARSE_IMAGE_ATTR
    nImageAttrValue = IMAGE_ATTR_SOURCE

    strImage = L"None"
    nWidth = -1
    nHeight = -1
    nAlign = HTML_WRAP_ALIGN_NONE

    CComponentTokenizerW lexer(pToken, nSize)
    while True:
        token = lexer.PeekNextToken()
        if token == L"":
            break

        match nState:
            case PARSE_IMAGE_ATTR:
                if token == L"src":
                    nImageAttrValue = IMAGE_ATTR_SOURCE
                    nState = PARSE_IMAGE_EQUAL
            elif token == L"width":
                nImageAttrValue = IMAGE_ATTR_WIDTH
                nState = PARSE_IMAGE_EQUAL
            elif token == L"height":
                nImageAttrValue = IMAGE_ATTR_HEIGHT
                nState = PARSE_IMAGE_EQUAL
            elif token == L"align":
                nImageAttrValue = IMAGE_ATTR_ALIGN
                nState = PARSE_IMAGE_EQUAL
            elif token == L"]":
                pPicItem = NTL_NEW CHtml_PictureItem(m_pParentComp)
                pPicItem.SetPicture(strImage.c_str(), nWidth, nHeight, nAlign)
                m_listItem.push_back(pPicItem)
                return
            else:
                return

            break
            case PARSE_IMAGE_EQUAL:
                if token == L"=":
                    nState = PARSE_IMAGE_DATA
            else:
                return
            break
            case PARSE_IMAGE_DATA:
                if nImageAttrValue == IMAGE_ATTR_SOURCE:
                    strImage = token
                elif nImageAttrValue == IMAGE_ATTR_WIDTH:
                    nWidth = _wtoi(token.c_str())
                elif nImageAttrValue == IMAGE_ATTR_HEIGHT:
                    nHeight = _wtoi(token.c_str())
                elif nImageAttrValue == IMAGE_ATTR_ALIGN:
                    if token == L"left":
                        nAlign = HTML_WRAP_ALIGN_LEFT
                    elif token == L"right":
                        nAlign = HTML_WRAP_ALIGN_RIGHT
                    elif token == L"center":
                        nAlign = HTML_WRAP_ALIGN_CENTER

                nState = PARSE_IMAGE_ATTR
            break
            case _:
                break

        lexer.PopToPeek()

def FlashTagHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    class AnonymousEnum8448(IntEnum):
        PARSE_FLASH_ATTR = auto()
        PARSE_FLASH_EQUAL = auto()
        PARSE_FLASH_DATA = auto()

    class AnonymousEnum7976(IntEnum):
        FLASH_ATTR_SOURCE = auto()
        FLASH_ATTR_WIDTH = auto()
        FLASH_ATTR_HEIGHT = auto()
        FLASH_ATTR_ALIGN = auto()
        FLASH_ATTR_RESIZE = auto()
        FLASH_ATTR_AUTOR = auto()

    nState = PARSE_FLASH_ATTR
    nFlashAttrValue = FLASH_ATTR_SOURCE

    strFlash = L"None"
    nWidth = -1
    nHeight = -1
    nAlign = HTML_WRAP_ALIGN_NONE
    nResizeType = CFlash.EXACTFIT
    bAutoRewind = True

    CComponentTokenizerW lexer(pToken, nSize)
    while True:
        token = lexer.PeekNextToken()
        if token == L"":
            break

        match nState:
            case PARSE_FLASH_ATTR:
                if token == L"src":
                    nFlashAttrValue = FLASH_ATTR_SOURCE
                    nState = PARSE_FLASH_EQUAL
            elif token == L"width":
                nFlashAttrValue = FLASH_ATTR_WIDTH
                nState = PARSE_FLASH_EQUAL
            elif token == L"height":
                nFlashAttrValue = FLASH_ATTR_HEIGHT
                nState = PARSE_FLASH_EQUAL
            elif token == L"align":
                nFlashAttrValue = FLASH_ATTR_ALIGN
                nState = PARSE_FLASH_EQUAL
            elif token == L"resize":
                nFlashAttrValue = FLASH_ATTR_RESIZE
                nState = PARSE_FLASH_EQUAL
            elif token == L"autor":
                nFlashAttrValue = FLASH_ATTR_AUTOR
                nState = PARSE_FLASH_EQUAL
            elif token == L"]":
                pFlashItem = NTL_NEW CHtml_FlashItem(m_pParentComp)
                pFlashItem.SetFlash( strFlash.c_str(), nWidth, nHeight, nAlign, nResizeType, bAutoRewind )
                m_listItem.push_back(pFlashItem)
                return
            else:
                return

            break
            case PARSE_FLASH_EQUAL:
                if token == L"=":
                    nState = PARSE_FLASH_DATA
            else:
                return
            break
            case PARSE_FLASH_DATA:
                if nFlashAttrValue == FLASH_ATTR_SOURCE:
                    strFlash = token
                elif nFlashAttrValue == FLASH_ATTR_WIDTH:
                    nWidth = _wtoi(token.c_str())
                elif nFlashAttrValue == FLASH_ATTR_HEIGHT:
                    nHeight = _wtoi(token.c_str())
                elif nFlashAttrValue == FLASH_ATTR_ALIGN:
                    if token == L"left":
                        nAlign = HTML_WRAP_ALIGN_LEFT
                    elif token == L"right":
                        nAlign = HTML_WRAP_ALIGN_RIGHT
                    elif token == L"center":
                        nAlign = HTML_WRAP_ALIGN_CENTER
                elif nFlashAttrValue == FLASH_ATTR_RESIZE:
                    if token == L"noscale":
                        nResizeType = CFlash.NOSCALE
                    elif token == L"showall":
                        nResizeType = CFlash.SHOWALL
                    elif token == L"exactfit":
                        nResizeType = CFlash.EXACTFIT
                elif nFlashAttrValue == FLASH_ATTR_AUTOR:
                    if token == L"true":
                        bAutoRewind = True
                    elif token == L"false":
                        bAutoRewind = False

                nState = PARSE_FLASH_ATTR
            break
            case _:
                break

        lexer.PopToPeek()

def BackPicTagHandler(self, pwcBuffer, pToken, nSize) -> "VOID":
    class AnonymousEnum2329(IntEnum):
        PARSE_BACKPIC_ATTR = auto()
        PARSE_BACKPIC_EQUAL = auto()
        PARSE_BACKPIC_DATA = auto()

    class AnonymousEnum3480(IntEnum):
        BACKPIC_ATTR_SOURCE = auto()
        BACKPIC_ATTR_WIDTH = auto()
        BACKPIC_ATTR_HEIGHT = auto()

    nState = PARSE_BACKPIC_ATTR
    nBackPicAttrValue = BACKPIC_ATTR_SOURCE

    strBackPic = L"None"
    nWidth = -1
    nHeight = -1

    CComponentTokenizerW lexer(pToken, nSize)
    while True:
        token = lexer.PeekNextToken()
        if token == L"":
            break

        match nState:
            case PARSE_BACKPIC_ATTR:
                if token == L"src":
                    nBackPicAttrValue = BACKPIC_ATTR_SOURCE
                    nState = PARSE_BACKPIC_EQUAL
            elif token == L"width":
                nBackPicAttrValue = BACKPIC_ATTR_WIDTH
                nState = PARSE_BACKPIC_EQUAL
            elif token == L"height":
                nBackPicAttrValue = BACKPIC_ATTR_HEIGHT
                nState = PARSE_BACKPIC_EQUAL
            elif token == L"]":
                pBackPicItem = NTL_NEW CHtml_BackPicItem(m_pParentComp)


                pBackPicItem.SetPicture(strBackPic.c_str(), nWidth, nHeight)
                m_listItem.push_back(pBackPicItem)

                return
            else:
                return

            break
            case PARSE_BACKPIC_EQUAL:
                if token == L"=":
                    nState = PARSE_BACKPIC_DATA
            else:
                return
            break
            case PARSE_BACKPIC_DATA:
                if nBackPicAttrValue == BACKPIC_ATTR_SOURCE:
                    strBackPic = token
                elif nBackPicAttrValue == BACKPIC_ATTR_WIDTH:
                    nWidth = _wtoi(token.c_str())
                elif nBackPicAttrValue == BACKPIC_ATTR_HEIGHT:
                    nHeight = _wtoi(token.c_str())

                nState = PARSE_BACKPIC_ATTR
            break
            case _:
                break

        lexer.PopToPeek()

#
# \brief Hyper Link Tag
# \param pwBuffer	(WCHAR*)
# \param pToken		(const WCHAR*)
# \param nSize		(INT)
def LinkTagHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    class AnonymousEnum8429(IntEnum):
        PARSE_LINK_ATTR = auto()
        PARSE_LINK_EQUAL = auto()
        PARSE_LINK_DATA = auto()

    class AnonymousEnum1896(IntEnum):
        LINK_ATTR_FILE = auto()
        LINK_ATTR_INDEX = auto()

    nState = PARSE_LINK_ATTR
    nLinkAttrValue = LINK_ATTR_FILE
    m_bLinkItem = True

    CComponentTokenizerW lexer(pToken, nSize)
    while True:
        token = lexer.PeekNextToken()
        if token == L"":
            break

        match nState:
            case PARSE_LINK_ATTR:
                if token == L"file":
                    nLinkAttrValue = LINK_ATTR_FILE
                    nState = PARSE_LINK_EQUAL
            elif token == L"index":
                nLinkAttrValue = LINK_ATTR_INDEX
                nState = PARSE_LINK_EQUAL
            elif token == L"]":
                return
            else:
                return

            break
            case PARSE_LINK_EQUAL:
                if token == L"=":
                    nState = PARSE_LINK_DATA
            else:
                return
            break
            case PARSE_LINK_DATA:
                if nLinkAttrValue == LINK_ATTR_FILE:
                    m_wstrLinkFileName = token.c_str()
                    m_byLinkType = eHTML_LINK_FILE
                elif nLinkAttrValue == LINK_ATTR_INDEX:
                    m_nLinkIndex = _wtoi(token.c_str())
                    m_byLinkType = eHTML_LINK_INTERFACE

                nState = PARSE_LINK_ATTR
            break
            case _:
                break

        lexer.PopToPeek()

def GetUserTagTableId(self, pToken, nSize) -> "UINT":
    nId = 0
    strId: "str" = None
    CComponentTokenizerW lexer(pToken, nSize)
    while True:
        token = lexer.PeekNextToken()
        if token == L"":
            break

        if token == L"=":
            strId = lexer.PeekNextToken()
            nId = (_wtoi(strId.c_str()))
            break

        lexer.PopToPeek()

    return nId

def UserTagNpcHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    str = L"npc"

    if m_fnUserTag:
        nId = GetUserTagTableId(pToken, nSize)
        (*m_fnUserTag)(L"npc", nId, str)

        AddTextItem(str.c_str(), HTML_META_KEY_NPC)

def UserTagObjectHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    str = L"object"

    if m_fnUserTag:
        nId = GetUserTagTableId(pToken, nSize)
        (*m_fnUserTag)(L"object", nId, str)

        AddTextItem(str.c_str(), HTML_META_KEY_OBJECT)

def UserTagMobHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    str = L"mob"

    if m_fnUserTag:
        nId = GetUserTagTableId(pToken, nSize)
        (*m_fnUserTag)(L"mob", nId, str)

        AddTextItem(str.c_str(), HTML_META_KEY_MOB)

def UserTagEtcHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    str = L"etc"

    if m_fnUserTag:
        nId = GetUserTagTableId(pToken, nSize)
        (*m_fnUserTag)(L"etc", nId, str)

        AddTextItem(str.c_str(), HTML_META_KEY_ETC)

def UserTagUserHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    str = L"user"

    if m_fnUserTag:
        (*m_fnUserTag)(L"user", 0, str)
        AddTextItem(str.c_str(), HTML_META_KEY_USER)

def UserTagClassHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    str = L"class"

    if m_fnUserTag:
        nId = GetUserTagTableId(pToken, nSize)
        (*m_fnUserTag)(L"class", nId, str)
        AddTextItem(str.c_str(), HTML_META_KEY_CLASS)

def UserTagRaceHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    str = L"race"

    if m_fnUserTag:
        nId = GetUserTagTableId(pToken, nSize)
        (*m_fnUserTag)(L"race", nId, str)
        AddTextItem(str.c_str(), HTML_META_KEY_RACE)

def UserTagPlaceHandler(self, pwcBuffer, pToken, nSize) -> "VOID":
    str = L"place"

    if m_fnUserTag:
        nId = GetUserTagTableId(pToken, nSize)
        (*m_fnUserTag)(L"place", nId, str )

        AddTextItem(str.c_str(), HTML_META_KEY_PLACE)

def UserTagItemHandler(self, pwcBuffer, pToken, nSize) -> "VOID":
    str = L"item"

    if m_fnUserTag:
        nId = GetUserTagTableId(pToken, nSize)
        (*m_fnUserTag)(L"item", nId, str )

        AddTextItem(str.c_str(), HTML_META_KEY_ITEM)

def UserTagQuestItemHandler(self, pwcBuffer, pToken, nSize) -> "VOID":
    str = L"questitem"

    if m_fnUserTag:
        nId = GetUserTagTableId(pToken, nSize)
        (*m_fnUserTag)(L"questitem", nId, str )

        AddTextItem(str.c_str(), HTML_META_KEY_QUESTITEM)

def UserTagSkillHandler(self, pwcBuffer, pToken, nSize) -> "VOID":
    str = L"skill"

    if m_fnUserTag:
        nId = GetUserTagTableId(pToken, nSize)
        (*m_fnUserTag)(L"skill", nId, str )

        AddTextItem(str.c_str(), HTML_META_KEY_SKILL)

def FontEndTagHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    m_wstrFontName = HTML_FONT_NAME
    m_nFontSize = HTML_FONT_SIZE
    m_CurTextColor = HTML_FONT_TEXT_COLOR
    m_nFontAttr = 0
    m_bInFontTag = False

def UnderLineEndTagHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    m_nFontAttr = m_nFontAttr & ~EZ_ATTR_UNDERLINE

def BoldEndTagHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    m_nFontAttr = m_nFontAttr & ~EZ_ATTR_BOLD

def AlignEndTagHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    m_dwCurrAlign = m_dwAlign

def LinkEndTagHandler(self, pwBuffer, pToken, nSize) -> "VOID":
    m_CurTextColor = HTML_FONT_TEXT_COLOR
    m_nFontAttr = 0

    m_bLinkItem = False
    m_byLinkType = eHTML_LINK_INVALID
    m_nLinkIndex = 0xFFFFFFFF
    m_wstrLinkFileName.clear()

def LinkUserTag(self, fnTag) -> "VOID":
    m_fnUserTag = fnTag

def SetFontRatio(self, fRatio) -> "VOID":
    m_fFontRatio = fRatio




END_GUI
