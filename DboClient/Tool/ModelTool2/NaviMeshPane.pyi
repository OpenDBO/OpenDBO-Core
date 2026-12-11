# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/NaviMeshPane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/NaviMeshPane.h` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)

#
# \ingroup ModelTool2
# \brief Navigation Mesh & Obstacle Mesh View Pane
#
# \date 2008-11-12
# \author agebreak
class CNaviMeshPane(CResizeFormView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # 동적 만들기에 사용되는 protected 생성자입니다.
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    class AnonymousEnum2992(IntEnum):
        IDD = IDD_NAVIMESHPANE
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    # #ifndef _WIN32_WCE
    def Dump(self, dc) -> None: ...
    # #endif
    # #endif

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CNaviMeshPane":
        return m_pInstance

    def SetObject(self, pObject) -> None: ...  #/< 오브젝트를 세팅한다.
    def Render(self) -> None: ...  #/< 선택된 메시를 렌더링한다.

    def OnInitialUpdate(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def CreateClump(self, strFileName) -> None: ...  #/< 네비게이션 메시를 생성한다.
    def RemoveAllClump(self) -> None: ...  #/< 네비게이션 메시 모두를 삭제한다.

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CNaviMeshPane" = None

    self.m_listNavi: "CListBox" = None
    self.m_listObs: "CListBox" = None
    list m_vecClump  #/< 생성된 네비게이션 메시를 담고 있는 벡터
    self.m_pObject: "CMTObject" = None
