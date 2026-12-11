# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CScriptFileExtractor.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CScriptFileExtractor.h` (234 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#////////////////////////////////////////////////////////////////////////////
#
# ScriptFileExtractor.h : Script File Extractor Class Header
#
#        Programed by June C. Kim (cynis@hotmail.com)
#
#        Last Update 2003.6.20
#
#/////////////////////////////////////////////////////////////////////////////

# #ifndef _INCLUDED_SCRIPT_EXTRACTOR_H_  (preprocessor? i barely know her)
_INCLUDED_SCRIPT_EXTRACTOR_H_ = True

#////////////////
# Header Table //
#////////////////

from BaseType import *  # noqa: F403 (it is fine)


#/////////////////////////////
# Type Pre-Definition Table //
#/////////////////////////////

CScriptFileExtractor = object  # forward declaration (python: "what is a forward declaration")
LPCSCRIPTFILEEXTRACTOR = CScriptFileExtractor


#/////////////////////////////
# Constant Definition Table //
#/////////////////////////////

SFE_INITIAL_SIZE = ( 256 )

SFE_STATE_FILELODING = ( 0x0001 )
SFE_STATE_PARSING = ( 0x0002 )
SFE_STATE_UNMODIFIED = ( 0x0010 )
SFE_STATE_MODIFIED = ( 0x0020 )
SFE_STATE_DISABLED = ( 0x8000 )

SFE_WORDTYPE_STRING = ( 0x0001 )
SFE_WORDTYPE_INT = ( 0x0002 )
SFE_WORDTYPE_FLOAT = ( 0x0003 )

SFE_WORDSTATE_OUTOFWORD = ( 0x0000 )
SFE_WORDSTATE_BEGINOFWORD = ( 0x0001 )
SFE_WORDSTATE_INWORD = ( 0x0002 )
SFE_WORDSTATE_ENDOFWORD = ( 0x0004 )
SFE_WORDSTATE_BEGINOFSTRING = ( 0x0010 )
SFE_WORDSTATE_INSTRING = ( 0x0020 )
SFE_WORDSTATE_ENDOFSTRING = ( 0x0040 )
SFE_WORDSTATE_BEGINOFVALUE = ( 0x0100 )
SFE_WORDSTATE_INVALUE = ( 0x0200 )
SFE_WORDSTATE_ENDOFVALUE = ( 0x0400 )
SFE_WORDSTATE_BEGINOFCOMMENT = ( 0x1000 )
SFE_WORDSTATE_INCOMMENT = ( 0x2000 )
SFE_WORDSTATE_ENDOFCOMMENT = ( 0x4000 )

SFE_INDEX_FIRSTLINE = ( 1 )
SFE_INDEX_FIRSTWORD = ( 1 )

SFE_INITIAL_STRING = ( None )
SFE_INITIAL_INT = ( 0 )
SFE_INITIAL_FLOAT = ( 0.0 )


#/////////////////////////
# Type Definition Table //
#/////////////////////////

@dataclass  # was a struct
class SScriptFileInfo:
    self.atFileName = [None] * MAX_PATH_LENGTH  # was TCHAR[MAX_PATH_LENGTH]
    self.wWordCount: "WORD" = None
SScriptFileInfo, SCRIPTFILEINFO, *LPSCRIPTFILEINFO


@dataclass  # was a struct
class SWordInfo:
    self.wLineIndex: "WORD" = None
    self.wWordIndex: "WORD" = None
    self.wWordType: "WORD" = None
    self.wWordLength: "WORD" = None
    self.lptWord: "TCHAR" = None
SWordInfo, WORDINFO, *LPWORDINFO


#//////////////////////////////
# class CScriptFileExtractor //
#//////////////////////////////

class CScriptFileExtractor:
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, lptFileName) -> "bool": ...
    def Destroy(self) -> "bool": ...

    def GetLastError(self, lpsErrorWordInfo=None) -> "DWORD": ...
    def SetLastError(self, dwErrorCode, lpsErrorWordInfo=None) -> None: ...

    def GetScriptFileInfo(self, lpsScriptFileInfo) -> "bool": ...
    def GetWordCount(self) -> "WORD":
        return m_wWordCount
    def GetFileName(self) -> "TCHAR":
        return m_atFileName

    def GetWordInfo(self, wWordIndex) -> "SWordInfo": ...

    def __operator__5b_5d__(self, wWordIndex) -> "SWordInfo": ...

    def Report(self, lptFileName) -> "bool": ...

    def SearchKeyword(self, rwIndex, lptKeyword, lptForbiddenChar=None) -> "bool": ...

    def GetString(self, rwIndex, rlptResultword, lptForbiddenChar=None) -> "bool": ...
    def GetInt(self, rwIndex, rnInt) -> "bool": ...
    def GetFloat(self, rwIndex, rfFloat) -> "bool": ...

    def GetStringAfterSearchKeyword(self, rwIndex, lptKeyword, rlptResultword, lptForbiddenSearchChar=None, lptForbiddenGetChar=None) -> "bool": ...
    def GetIntAfterSearchKeyword(self, rwIndex, lptKeyword, rnInt, lptForbiddenSearchChar=None) -> "bool": ...
    def GetFloatAfterSearchKeyword(self, rwIndex, lptKeyword, rfFloat, lptForbiddenSearchChar=None) -> "bool": ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...

    def ExpandWordList(self, wNewWordListCount) -> "bool": ...
    def DestroyWordList(self) -> None: ...

    def ReadScript(self, hFile, lpptTextBuffer) -> "long": ...
    def ParseScript(self, dwTextSize, lptTextBuffer) -> "bool": ...

    def InsertWord(self, lpsWordInfo) -> "bool": ...

    def CreateFileSafe(self, lpctstrFileName, bForRead) -> "HANDLE": ...

    # protected:  (we are all consenting adults here)

    self.m_atFileName = [None] * MAX_PATH_LENGTH  # was TCHAR[MAX_PATH_LENGTH]

    self.m_wState: "WORD" = None

    self.m_wMaxWordCount: "WORD" = None
    self.m_wWordCount: "WORD" = None

    self.m_dwErrorCode: "DWORD" = None
    self.m_psErrorWordInfo: "SWordInfo" = None

    self.m_ppsWordList: "SWordInfo" = None

    # public:  (we are all consenting adults here)

    def StringToLong(self, lptString) -> "long": ...
    def StringToFloat(self, lptString) -> "float": ...

    # public:  (we are all consenting adults here)

    self.INITIAL_SIZE: "WORD" = None

    self.STATE_FILELODING: "WORD" = None
    self.STATE_PARSING: "WORD" = None
    self.STATE_UNMODIFIED: "WORD" = None
    self.STATE_MODIFIED: "WORD" = None
    self.STATE_DISABLED: "WORD" = None

    self.WORDTYPE_STRING: "WORD" = None
    self.WORDTYPE_INT: "WORD" = None
    self.WORDTYPE_FLOAT: "WORD" = None

    self.WORDSTATE_OUTOFWORD: "WORD" = None
    self.WORDSTATE_BEGINOFWORD: "WORD" = None
    self.WORDSTATE_INWORD: "WORD" = None
    self.WORDSTATE_ENDOFWORD: "WORD" = None
    self.WORDSTATE_BEGINOFSTRING: "WORD" = None
    self.WORDSTATE_INSTRING: "WORD" = None
    self.WORDSTATE_ENDOFSTRING: "WORD" = None
    self.WORDSTATE_BEGINOFVALUE: "WORD" = None
    self.WORDSTATE_INVALUE: "WORD" = None
    self.WORDSTATE_ENDOFVALUE: "WORD" = None
    self.WORDSTATE_BEGINOFCOMMENT: "WORD" = None
    self.WORDSTATE_INCOMMENT: "WORD" = None
    self.WORDSTATE_ENDOFCOMMENT: "WORD" = None

    self.INDEX_FIRSTLINE: "WORD" = None
    self.INDEX_FIRSTWORD: "WORD" = None

    self.INITIAL_STRING: "LPSTR" = None
    self.INITIAL_INT: "long" = None
    self.INITIAL_FLOAT: "float" = None

    # Friend Functions

    # friend bool IsString( SWordInfo * lpsWordInfo )  (python has no friends)
    if True:  # scoped block (python does not have those, so here is an if)
        return ( ( lpsWordInfo != None ) ? ( (lpsWordInfo.wWordType == SFE_WORDTYPE_STRING ) ? True : False ) : False )

    # friend bool IsInt( SWordInfo * lpsWordInfo )  (python has no friends)
    if True:  # scoped block (python does not have those, so here is an if)
        return ( ( lpsWordInfo != None ) ? ( (lpsWordInfo.wWordType == SFE_WORDTYPE_INT ) ? True : False ) : False )

    # friend bool IsFloat( SWordInfo * lpsWordInfo )  (python has no friends)
    if True:  # scoped block (python does not have those, so here is an if)
        return ( ( lpsWordInfo != None ) ? ( (lpsWordInfo.wWordType == SFE_WORDTYPE_FLOAT ) ? True : False ) : False )

    # friend const TCHAR * MakeString( SWordInfo * lpsWordInfo )  (python has no friends)
    if True:  # scoped block (python does not have those, so here is an if)
        return lpsWordInfo.lptWord

    # friend long MakeInt( SWordInfo * lpsWordInfo )  (python has no friends)
    if True:  # scoped block (python does not have those, so here is an if)
        return StringToLong( lpsWordInfo.lptWord )

    # friend float MakeFloat( SWordInfo * lpsWordInfo )  (python has no friends)
    if True:  # scoped block (python does not have those, so here is an if)
        return StringToFloat( lpsWordInfo.lptWord )

# #endif _INCLUDED_SCRIPT_EXTRACTOR_H_

#////////////////////////////////////////////////////////////////////////////
#
# End of File : ScriptExtractor.h
#
#////////////////////////////////////////////////////////////////////////////
