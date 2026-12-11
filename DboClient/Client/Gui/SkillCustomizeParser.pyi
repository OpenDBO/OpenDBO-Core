# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SkillCustomizeParser.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/SkillCustomizeParser.h` (273 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: SkillCustomizeParser.h
# Desc: SkillCustomize Script Parser
#
# 2008.11.10 Peessi@hitel.net
# To Be Desired:
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __SKILL_CUSTOMIZE_PARSER_H__  (preprocessor? i barely know her)
__SKILL_CUSTOMIZE_PARSER_H__ = True

from gui_precomp import *  # noqa: F403 (it is fine)
from guicore_precomp import *  # noqa: F403 (it is fine)
from SkillTable import *  # noqa: F403 (it is fine)
from HTBSetTable import *  # noqa: F403 (it is fine)
from ActionTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)

class SKILL_CUSTOMIZE_SKILL_TYPE(IntEnum):
    SKILL_TYPE_SKILL = auto()
    SKILL_TYPE_HTB = auto()
    SKILL_TYPE_ACTION = auto()

    SKILL_TYPE_INVALID = 255

class SKILL_CUSTOMIZE_LINE_TYPE(IntEnum):
    LINE_TYPE_UPGRADE = auto()
    LINE_TYPE_OPTION = auto()

    LINE_TYPE_INVALID = 255

class SKILL_CUSTOMIZE_LINE_POS(IntEnum):
    LINE_POS_LEFT = auto()
    LINE_POS_UP = auto()
    LINE_POS_RIGHT = auto()
    LINE_POS_DOWN = auto()

    LINE_POS_INVALID = 255

@dataclass  # was a struct
class stLINE_PATH:
    self.byDirection: "RwUInt8" = None
    self.nX: "RwInt32" = None
    self.nY: "RwInt32" = None

    def SetLinePath(self, _byDirection, _nX, _nY) -> "VOID":
        byDirection = _byDirection
        nX = _nX
        nY = _nY

CSkillCustomizeSkillItem = object  # forward declaration (python: "what is a forward declaration")

class CSkillCustomizeLineItem:
    # public:  (we are all consenting adults here)
    #! Type
    #struct stLINESURFACE
    #{
    #	enum SURFACETYPE { UPGRADE_ARROW, UPGRADE_BAR, SUB_VERTICAL, SUB_HORIZONTAL, SUB_LEFTDOWN, SUB_LEFTTOP, SUB_RIGHTDOWN, SUB_RIGHTTOP };

    #	gui::CSurface	surface;
    #	RwUInt8			byType;
    #};
    @dataclass  # was a struct
    class stLINEPOS:
        self.pos: "CPos" = None
        self.byDirection: "RwUInt8" = None

    LIST_SURFACE = list
    LIST_SURFACE_ITER = list.iterator

    #! Constructor
    def __init__(self, pParent, byLineType, byBeginPos, byEndPos, pBeginSkill, pEndSkill, strLineName, strReport): ...
    def __del__(self, arg1): ...

    #! Operation
    def Show(self, bShow) -> "VOID": ...
    def SetAlpha(self, byAlpha) -> "VOID": ...
    def SetActive(self, bActive) -> "VOID": ...

    #! Attribute
    def GetLineType(self, arg1) -> "RwUInt8":
        return m_byLineType
    def GetBottomPos(self, arg1) -> "RwInt32": ...

    # private:  (we are all consenting adults here)
    #! Implement
    def GetLineSurface(self, surfacename) -> "gui.CSurface": ...
    def SetLineSurface(self, Surface, ActiveSurface, rect) -> "VOID": ...
    def GetLinePath(self, pLinePath, byLinePos, pSkill, byLineSize) -> "VOID": ...
    def CalcLinePath(self, pCurrentPath, pDestPath, pBeginSkill, pEndSkill, byLineSize, strLineName, strReport) -> "RwBool": ...
    def LineError(self, strLineName, strReport) -> "VOID": ...

    #! Variable
    self.m_listLineSurface: "LIST_SURFACE" = None
    self.m_listActiveLineSurface: "LIST_SURFACE" = None
    self.m_ppnlLine: "gui.CPanel" = None
    self.m_byLineType: "RwUInt8" = None

class CSkillCustomizeSkillItem:
    # public:  (we are all consenting adults here)
    #! TYPE
    class TYPE(IntEnum):
        SKILL = auto()
        HTB = auto()
        ACTION = auto()
    LIST_LINEITEM = list
    LIST_LINEITEM_ITER = list.iterator

    #! Constructor
    def __init__(self, pParent, bySkillType, pTblData, bMastery, nX, nY, pSurfaceManager, strReport): ...
    def __del__(self, arg1): ...

    #! Operation
    def Show(self, bShow) -> "VOID": ...
    def SetAlpha(self, byAlpha) -> "VOID": ...
    def SetColor(self, byRed, byGreen, byBlue) -> "VOID": ...
    def SetActive(self, bActive, pstrReport=None, pbSPUseBtn=None, pbRPUseBtn=None) -> "VOID": ...

    def SetLineShow(self, bShow, byLineType) -> "VOID": ...
    def SetLineAlpha(self, byAlpha, byLineType) -> "VOID": ...
    def SetLineActive(self, bActive, byLineType) -> "VOID": ...

    def SetInitSkill(self, arg1) -> "VOID": ...
    def SetSkillData(self, pData) -> "VOID": ...
    def SetLine(self, pLineItem) -> "VOID": ...

    def SetIconTexture(self, pTexture) -> "VOID": ...
    def SetIconTexture(self, szFileName) -> "VOID": ...
    def UnsetIconTexture(self, arg1) -> "VOID": ...

    #! Attribute
    def GetBaseSkillIndex(self, arg1) -> "RwUInt32":
        return m_uiBaseSkillIndex
    def GetSkillData(self, arg1) -> "sTBLDAT":
        return m_pTblData
    def GetSkillType(self, arg1) -> "RwUInt8":
        return m_bySkillType
    def GetSkillPosition(self, arg1) -> "CRectangle": ...
    def GetBottomPos(self, arg1) -> "RwInt32": ...
    def GetSkillScreenRect(self) -> "CRectangle": ...
    def GetSkillRectangle(self) -> "CRectangle": ...

    def GetSkillIcon(self, arg1) -> "gui.CPanel":
        return m_ppnlIcon
    def GetSPButton(self, arg1) -> "gui.CButton":
        return m_pbtnSPUse
    def GetRPButton(self, arg1) -> "gui.CButton":
        return m_pbtnRPUse

    def IsShow(self, arg1) -> "bool": ...
    def IsMasterySkill(self, arg1) -> "RwBool":
        return m_bMastery

    # private:  (we are all consenting adults here)
    #! Implement
    def CreateTexture(self, szFileName, bCreateFlag) -> "gui.CTexture": ...
    def DeleteTexture(self, ppTexture, bCreateFlag) -> "VOID": ...

    #! Variable
    self.m_ppnlBack: "gui.CPanel" = None
    self.m_ppnlIcon: "gui.CPanel" = None
    self.m_pbtnSPUse: "gui.CButton" = None
    self.m_pbtnRPUse: "gui.CButton" = None
    self.m_pstbMasteryName: "gui.CStaticBox" = None

    self.m_listLineItem: "LIST_LINEITEM" = None

    self.m_uiBaseSkillIndex: "RwUInt32" = None
    self.m_bySkillType: "RwUInt8" = None
    self.m_pTblData: "sTBLDAT" = None

    self.m_bIconTextureCreated: "RwBool" = None
    self.m_bMastery: "RwBool" = None

@dataclass  # was a struct
class stSKILLCUSTOMIZEPARSEDDATA:
    def __init__(self, byType):
        m_byType = byType

    class TYPE(IntEnum):
        SKILL = auto()
        LINE = auto()
        TYPE_INVALID = auto()
    @abstractmethod
    def SetData(self, szDataName, szDataValue, strReport) -> "RwBool": ...
    def SetName(self, szName) -> "VOID":
        m_strName = szName

    def GetName(self, arg1) -> "str":
        return m_strName
    def GetType(self, arg1) -> "RwUInt8":
        return m_byType

    self.m_strName: "str" = None
    self.m_byType: "RwUInt8" = None

@dataclass  # was a struct
class stSKILLCUSTOMIZEPARSEDSKILL(stSKILLCUSTOMIZEPARSEDDATA):
    def __init__(self, byType): ...

    def SetData(self, szDataName, szDataValue, strReport) -> "RwBool": ...

    self.nX: "RwInt32" = None
    self.nY: "RwInt32" = None
    self.bMastery: "RwBool" = None
    self.tblidx: "RwUInt32" = None
    self.bySkillType: "RwUInt8" = None

# Line은 일단 담아두었다가 Skill이 생성 종료되면 생성, 그 때를 위한 보존객체.
@dataclass  # was a struct
class stSKILLCUSTOMIZEPARSEDLINE(stSKILLCUSTOMIZEPARSEDDATA):
    def __init__(self, byType): ...

    def SetData(self, szDataName, szDataValue, strReport) -> "RwBool": ...
    def GetPosition(self, szValue) -> "RwUInt8": ...

    self.strBeginSkillName: "str" = None
    self.strEndSkillName: "str" = None
    self.byBeginLinePos: "RwUInt8" = None
    self.byEndLinePos: "RwUInt8" = None
    self.byLineType: "RwUInt8" = None

class CSkillCustomizeParser:
    # public:  (we are all consenting adults here)
    #! Type
    MAP_SKILLITEM = dict  # 이 데이터가 원본.
    MAP_SKILLITEM_ITER = dict.iterator

    # SKILL Item이 생성된 후 삭제.
    MAP_PARSED_LINEDATA = dict
    MAP_PARSED_LINEDATA_ITER = dict.iterator
    MAP_PARSED_SKILLDATA = dict
    MAP_PARSED_SKILLDATA_ITER = dict.iterator

    #! Constructor
    def __init__(self, szFileName): ...
    def __del__(self, arg1): ...

    #! Operation
    def GenerateGuiItem(self, pParent) -> "RwBool": ...
    def GetComponentMap(self, arg1) -> "MAP_SKILLITEM":
        return m_mapSkillItem
    def ReadError(self, strError) -> "VOID":
        strError = m_strError

    def IsValidType(self, szTypeName) -> "stSKILLCUSTOMIZEPARSEDDATA": ...

    #! Static Operation 생성전에 미리 지정주어야 함.
    def SetCommonData(self, pSkillTable, pHTBTable, pActionTable, pTextTable, pSurfaceManager) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implements
    def CheckStaticValue(self, arg1) -> "RwBool": ...
    def DeleteParsedItem(self, arg1) -> "VOID": ...
    def ErrorBeforeThis(self, pData) -> "VOID": ...

    #! Variable
    self.m_mapSkillItem: "MAP_SKILLITEM" = None
    self.m_mapParsedLineData: "MAP_PARSED_LINEDATA" = None
    self.m_mapParsedSkillData: "MAP_PARSED_SKILLDATA" = None

    self.m_strError: "str" = None

    # public:  (we are all consenting adults here)
    self.m_pSkillTable: "CSkillTable" = None
    self.m_pHTBTable: "CHTBSetTable" = None
    self.m_pActionTable: "CActionTable" = None
    self.m_pTextTable: "CTextAllTable" = None

    self.m_pSurfaceManager: "gui.CSurfaceManager" = None

# #endif//__SKILL_CUSTOMIZE_PARSER_H__
