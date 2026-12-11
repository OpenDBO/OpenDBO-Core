# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/FieldUIManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/FieldUIManager.h` (214 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# pragma once: Python only imports a module once, so this is now a feature

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# class CFieldUIManager
# {
# friend class CMergeUIManager;
#
# public:
# 	CFieldUIManager(void);
# 	virtual ~CFieldUIManager(void);
#
# private:
# 	enum eFIELDUI_CASE
# 	{
# 		eFC_IDLE_MAP = 0,
# 		eFC_MOVE_MAP,
# 		eFC_DRAG_MAP,
# 	};
#
# 	enum eFIELDUI_DIR
# 	{
# 		eFD_N = 0,
# 		eFD_E,
# 		eFD_S,
# 		eFD_W,
# 	};
#
# private:
# 	struct sFIELD_UIMAP
# 	{
# 		RwIm2DVertex	_Panel[4];
# 		RwTexture*		_pTextureField;
# 		RECT			_Collision;
# 		RwReal			_FieldUVTabSize;
# 	};
#
# 	struct sDRAG_INFO
# 	{
# 		RECT			_Rect;
# 		POINT			_SPos, _EPos;
# 		RwIm2DVertex	_Line[4];
# 		RwTexture*		_pTextureField;
# 		bool			_bRender;
# 	};
#
# 	struct sCAM_INFO
# 	{
# 		RwIm2DVertex	_Line[4];
# 		RwTexture*		_pTextureCamera;
# 		bool			_bRender;
# 	};
#
# 	struct sFIELD_INFO
# 	{
# 		RwIm2DVertex	_Line[4];
# 		bool			_bRender;
# 	};
#
# private:
# 	RwInt32			m_FieldGridNum;
# 	RwInt32			m_FieldGridSize;
#
# 	bool			m_Update;
# 	bool			m_Working;
# 	eFIELDUI_CASE	m_State;
# 	RwIm2DVertex	m_GridPanel[4];
# 	RwTexture*		m_pTextureGrid;
# 	sFIELD_UIMAP	m_FieldUIMap;
# 	sDRAG_INFO		m_FieldDrag;
# 	sCAM_INFO		m_CamInfo;
# 	sFIELD_INFO		m_FieldInfo;
#
# private:
# 	RECT	GetCurFieldArea2World();
# 	POINT	GetFieldSPosInFieldUIMap(RwReal x, RwReal z);
#
# public:
# 	RwBool  IsSingleSelected();
# 	RwBool  IsSelected();
# 	RwBool	IsCollidedInCurFieldArea(RECT& rt);
# 	RwBool	IsCollidedInCurFieldArea(RwInt32 nX, RwInt32 nY);
# 	RwBool	IsCollided(RwInt32 nX, RwInt32 nY);
# 	RwBool	IsWorking();
#
# 	RwV3d	GetWorldPT(RwV3d& FieldUIMapPT);
# 	RwV3d	GetFieldMidPos();
# 	RECT	GetFieldDragInfo();
# 	RwInt32	GetFieldGridSize() { return m_FieldGridSize; }
#
# 	void	MoveFieldUIMap(eFIELDUI_DIR Dir);
# 	void	Switch(bool OnOff = TRUE) { m_Working = OnOff; }
#
# 	void	Restore();
# 	void	Create();
# 	void	Delete();
# 	void	UpdateRenderInfo();
# 	void	Update();
# 	void	Render();
# 	void	RenderText(RtCharset* _pCharset);
#
# 	void	LoadFieldTexture(const char* pName);
# };

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

class CFieldUIManager:
    # friend class CMergeUIManager  (python has no friends)

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)
    class eFIELDUI_CASE(IntEnum):
        eFC_IDLE_MAP = 0
        eFC_MOVE_MAP = auto()
        eFC_DRAG_MAP = auto()

    class eFIELDUI_DIR(IntEnum):
        eFD_N = 0
        eFD_E = auto()
        eFD_S = auto()
        eFD_W = auto()

    # private:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sFIELD_UIMAP:
        self._Panel = [None] * 4  # was RwIm2DVertex[4]
        self._pTextureField: "RwTexture" = None
        self._Collision: "RECT" = None
        self._FieldUVTabSize: "RwReal" = None

    @dataclass  # was a struct
    class sDRAG_INFO:
        self._Rect: "RECT" = None
        POINT _SPos, _EPos
        self._Line = [None] * 4  # was RwIm2DVertex[4]
        self._pTextureField: "RwTexture" = None
        self._bRender: "bool" = None

    @dataclass  # was a struct
    class sCAM_INFO:
        self._Line = [None] * 4  # was RwIm2DVertex[4]
        self._pTextureCamera: "RwTexture" = None
        self._bRender: "bool" = None

    @dataclass  # was a struct
    class sFIELD_INFO:
        self._Line = [None] * 4  # was RwIm2DVertex[4]
        self._bRender: "bool" = None

    # private:  (we are all consenting adults here)
    self.m_iWorldFieldSize: "RwInt32" = None
    self.m_iWorldFieldNum: "RwInt32" = None

    self.m_FieldGridNum: "RwInt32" = None
    self.m_FieldGridSize: "RwInt32" = None

    self.m_Update: "bool" = None
    self.m_Working: "bool" = None
    self.m_State: "eFIELDUI_CASE" = None
    self.m_GridPanel = [None] * 4  # was RwIm2DVertex[4]
    self.m_pTextureGrid: "RwTexture" = None
    self.m_FieldUIMap: "sFIELD_UIMAP" = None
    self.m_FieldDrag: "sDRAG_INFO" = None
    self.m_CamInfo: "sCAM_INFO" = None
    self.m_FieldInfo: "sFIELD_INFO" = None

    # private:  (we are all consenting adults here)
    def GetCurFieldArea2World(self) -> "RECT": ...
    def GetFieldSPosInFieldUIMap(self, x, z) -> "POINT": ...

    # public:  (we are all consenting adults here)
    def IsSingleSelected(self) -> "RwBool": ...
    def IsSelected(self) -> "RwBool": ...
    def IsCollidedInCurFieldArea(self, rt) -> "RwBool": ...
    def IsCollidedInCurFieldArea(self, nX, nY) -> "RwBool": ...
    def IsCollided(self, nX, nY) -> "RwBool": ...
    def IsWorking(self) -> "RwBool": ...

    def GetWorldPT(self, FieldUIMapPT) -> "RwV3d": ...
    def GetFieldMidPos(self) -> "RwV3d": ...
    def GetFieldDragInfo(self) -> "RECT": ...
    def GetFieldGridSize(self) -> "RwInt32":
        return m_FieldGridSize

    def MoveFieldUIMap(self, Dir) -> None: ...
    def Switch(self, OnOff=True) -> None:
        m_Working = OnOff

    def Restore(self) -> None: ...
    def Create(self, iWorldFieldNum, iFieldSize) -> None: ...
    def Delete(self) -> None: ...
    def UpdateRenderInfo(self) -> None: ...
    def Update(self) -> None: ...
    def Render(self) -> None: ...
    def RenderText(self, _pCharset) -> None: ...

    def LoadFieldTexture(self, pName) -> None: ...

    def ApplyFieldProp(self, pNtlFieldProp, eNtlFieldPropID) -> None: ...
