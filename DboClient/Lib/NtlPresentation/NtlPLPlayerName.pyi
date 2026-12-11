# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLPlayerName.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLPlayerName.h` (187 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLPlayerName.h
# Author		: HyungSuk Jang
# Copyright	: (주)NTL
# Date			: 2005. 11. 24
# Abstract		: Presentation layer player name entity class
#
# Desc         :
#

# #ifndef __NTL_PLPLAYERNAME_H__  (preprocessor? i barely know her)
__NTL_PLPLAYERNAME_H__ = True

from NtlPLAttach import *  # noqa: F403 (it is fine)
from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlPLEmblemMaker import *  # noqa: F403 (it is fine)


from gui_font import *  # noqa: F403 (it is fine)
from gui_texture import *  # noqa: F403 (it is fine)

# Texture의 1 Size에 가장 뚜렷하게 보이는 폴리곤 사이즈
# Textrue Size에 곱해주면 가장 뚜렷하게 보이는 폴리곤 사이즈를 내놓는다.
# ex) 512 * PLAYERNAME_BOX_BASIS_CX = 2.0f
PLAYERNAME_BOX_BASIS_CX = 0.00390625
PLAYERNAME_BOX_BASIS_CY = 0.00625

# emblem quad, same as the TW client: fixed size regardless of the emblem texture size,
# its bottom sits PLAYERNAME_EMBLEM_OFFSET_Y above the bottom of the name line
PLAYERNAME_EMBLEM_WIDTH = 0.18
PLAYERNAME_EMBLEM_HEIGHT = 0.234
PLAYERNAME_EMBLEM_OFFSET_Y = 0.03

PLAYERNAME_BOX_OFFSET = 0.002
PLAYERNAME_NICK_OFFSET = 0.08;

PLAYERNAME_VERTEX_COUNT = 4

# When outputting the player name, curl according to distance.
PLAYERNAME_DIST = 100.0 // changed from 40 to 100 by daneos. To make names visible
PLAYERNAME_CAMERA__BOUNDING_RADIUS = 0.1

PLAYERNAME_LINE_INTERVAL_Y = 5

# FONT SIZE
##define dNTL_PLAYERNAME_FONTSIZE_NAME	230
##define dNTL_PLAYERNAME_FONTSIZE_GUILD	180
# modified by kell ( 2008. 7. 1 기획팀요청 )
dNTL_PLAYERNAME_FONTSIZE_NAME = 200
dNTL_PLAYERNAME_FONTSIZE_GUILD = 200
dNTL_PLAYERNAME_FONTSIZE_NICK = 190
dNTL_PLAYERNAME_FONTSIZE_TITLE = 200

# Flag
dNTL_PL_FLAG_NAME = 0x00000001
dNTL_PL_FLAG_GUILD = 0x00000002
dNTL_PL_FLAG_EMBLEM = 0x00000004
dNTL_PL_FLAG_NICK = 0x00000008
dNTL_PL_FLAG_TITLE = 0x00000010

#
# \brief PlayerNameEntity의 자료구조
@dataclass  # was a struct
class SPLPlayerNameCreateParam(SPLEntityCreateParam):
    self.pName: "WCHAR" = None
    self.Color: "COLORREF" = None
    self.fCullDist: "RwReal" = None
    self.pGuildName: "WCHAR" = None
    self.ColorGuild: "COLORREF" = None
    self.pTitleName: "WCHAR" = None
    self.ColorTitle: "COLORREF" = None
    self.pEmblemFactor: "sEmblemFactor" = None

    def __init__(self):
        super().__init__()  # was a C++ initializer list: pName(NULL)
        ,Color(RGB(255,255,255))
    ,fCullDist(PLAYERNAME_DIST)
    ,pGuildName(None)
    ,ColorGuild(RGB(255,255,255))
    def pTitleName(self, arg1) -> ",":
        def ColorTitle(self, arg1) -> ",":
            ,pEmblemFactor(None)

#
# \ingroup presentation
class CNtlPLPlayerName(CNtlPLAttach):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pParam=None) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Update(self, fElapsed) -> "RwBool": ...
    def Render(self) -> "RwBool": ...
    def SetProperty(self, pData) -> "RwBool":
        return True

    def SetAlpha(self, byValue) -> None: ...
    def GetAlpha(self) -> "__ RwUInt8":
        return m_byAlpha

    def __operator__6e_65_77__(self, size) -> None: ...
    def __operator__64_65_6c_65_74_65__(self, pObj) -> None: ...

    def IsExistEmblemTexture(self) -> "RwBool": ...

    def SetVisible(self, bVisible) -> None: ...
    def EnablePlayerNameVisible(self, bVisible) -> None: ...
    def IsEnablePlayerNameVisible(self) -> "RwBool": ...
    def SetCameraCullin(self, bCullin) -> None: ...

    # protected:  (we are all consenting adults here)
    def AllVertexInit(self) -> None: ...
    def VertexAssign(self) -> None: ...

    def NameVertexAssign(self) -> None: ...
    def EmblemVertexAssign(self) -> None: ...
    def NickNameVertexAssign(self) -> None: ...

    def GetAdjustPolygonWidth(self, nSize) -> "RwReal": ...
    def GetAdjustPolygonHeight(self, nSize) -> "RwReal": ...

    def CreateNameTexture(self, pName) -> "RwBool": ...
    def CreateTitleNameTexture(self, pTitleName) -> "RwBool": ...
    def CreateGuildNameTexture(self, pGuildName) -> "RwBool": ...
    def CreateGuildEmblemTexture(self, pEmblemFactor) -> "RwBool": ...
    def CreateNickNameTexture(self, pNickName) -> "RwBool": ...

    def RenderName(self) -> "RwBool": ...
    def RenderEmblem(self) -> "RwBool": ...
    def RenderNick(self) -> "RwBool": ...

    # public:  (we are all consenting adults here)
    def SetPosition(self, pPos) -> None: ...
    def GetPosition(self) -> "RwV3d": ...

    def SetNameColor(self, pwcName, color) -> None: ...
    def SetNameColor(self, pwcName, color, pwcGuildName, guildcolor, pEmblemFactor, pwcTitleName, titlecolor) -> None: ...
    def SetNickNameColor(self, pwcTitle, color) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_bCameraCullIn: "RwBool" = None  #/< 카메라에 컬링되는가
    self.m_fCullDist: "RwReal" = None  #/< 컬링 거리

    self.m_bNameVisible: "RwBool" = None  #/< Whether or not the PlayerName can be Visible
    self.m_bTitleNameVisible: "RwBool" = None  #/< Whether or not the TitleName can be Visible

    self.m_pFont: "gui.CGuiFont" = None  #/< Name Font
    self.m_pGuildFont: "gui.CGuiFont" = None  #/< Guild Name Font
    self.m_pNickFont: "gui.CGuiFont" = None  #/< Nick Font
    self.m_pTitleFont: "gui.CGuiFont" = None  #/< Title Name Font

    self.m_pTexture: "gui.CTexture" = None  #/< Name & Guild Texture & title
    self.m_pEmblemTexture: "RwTexture" = None  #/< Emblem Texture
    self.m_pNickTexture: "gui.CTexture" = None  #/< Nick Texture

    self.m_posNameSize: "CPos" = None  #/< The pixel size of the name.
    self.m_posGuildNameSize: "CPos" = None  #/< The pixel size of the guild name
    self.m_posNickNameSize: "CPos" = None  #/< Nick's pixel size
    self.m_posTitleNameSize: "CPos" = None  #/< Title pixel size

    self.m_v3WorldPosition: "RwV3d" = None  #/< PlayerName Entity의 월드 포지션

    self.m_v3Pos = [None] * PLAYERNAME_VERTEX_COUNT  # was RwV3d[PLAYERNAME_VERTEX_COUNT]  #/< 이름과 길드 이름의 로컬 좌표
    self.m_3dVertices = [None] * PLAYERNAME_VERTEX_COUNT  # was RwIm3DVertex[PLAYERNAME_VERTEX_COUNT]  #/< 실제 오브젝트를 그릴 때 사용될 버텍스 버퍼

    self.m_v3EmblemPos = [None] * PLAYERNAME_VERTEX_COUNT  # was RwV3d[PLAYERNAME_VERTEX_COUNT]  #/< 길드 엠블렘의 로컬 좌표
    self.m_3dEmblemVertices = [None] * PLAYERNAME_VERTEX_COUNT  # was RwIm3DVertex[PLAYERNAME_VERTEX_COUNT]  #/< 엠블렘 오브젝트를 그릴 때 사용될 버텍스 버퍼

    self.m_v3NickPos = [None] * PLAYERNAME_VERTEX_COUNT  # was RwV3d[PLAYERNAME_VERTEX_COUNT]
    self.m_3dNickVertices = [None] * PLAYERNAME_VERTEX_COUNT  # was RwIm3DVertex[PLAYERNAME_VERTEX_COUNT]

    self.m_matWorld: "RwMatrix" = None  #/< 카메라의 역행렬과 스케일 값으로 구한 월드 행렬
    self.m_byAlpha: "RwUInt8" = None  #/< PlayerName의 Alpha

    self.m_byFlag: "RwUInt32" = None  #/< 출력되거나 로컬 좌표를 계산하는 상태 태그

# #endif
