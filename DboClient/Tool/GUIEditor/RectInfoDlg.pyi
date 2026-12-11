# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/RectInfoDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/GUIEditor/RectInfoDlg.h` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from Control.PropTree import *  # noqa: F403 (it is fine)

# CRectInfoDlg 대화 상자입니다.

class CRectInfoDlg(CDialog):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum6898(IntEnum):
        IDD = IDD_RECTINFODLG

    class PROPERTY_ID(IntEnum):
        PROPERTY_NONE = 0

        PROPERTY_CAPTION = auto()
        PROPERTY_MOUSEPT = auto()
        PROPERTY_GROUP_RECT = auto()
        PROPERTY_RECT_XY = auto()
        PROPERTY_RECT_WH = auto()
        PROPERTY_RGBA = auto()
        # For Test
        #PROPERTY_ORIMOUSE,			// 변환되기 전의 마우스 좌표.
        #PROPERTY_OFFSET,			// 옵셋
        #PROPERTY_SRCRECT,			// 찍히고 있는 영역
        #PROPERTY_CLIENTRECT			// 클라이언트 영역

    # Operation
    def SetMousePoint(self, point) -> None: ...
    def SetSelectedRect(self, rect) -> None: ...
    #void	SetOffset( CPoint& offset );
    #void	SetOriMousePoint( CPoint& point );
    #void	SetSrcRect( CRect& rect );
    #void	SetClientRect( CRect& rect );

    # protected:  (we are all consenting adults here)
    self.m_PropertyTree: "CPropTree" = None
    self.m_bInitialized: "BOOL" = None

    # protected:  (we are all consenting adults here)
    # Internal Function
    def InitProperty(self) -> None: ...  # 항목 설정.

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
