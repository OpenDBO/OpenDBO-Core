# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PathMeshFindDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/PathMeshFindDlg.h` (178 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)
from NtlWorldFileMemAccessor import *  # noqa: F403 (it is fine)

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #ifdef dNTL_WORLD_FILE  (preprocessor? i barely know her)

class CPathMeshFindDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum2648(IntEnum):
        IDD = IDD_PATH_MESH_FIND

    class ESEARCHLIST(IntEnum):
        ESEARCHLIST_NAME = auto()
        ESEARCHLIST_POS_X = auto()
        ESEARCHLIST_POS_Y = auto()
        ESEARCHLIST_POS_Z = auto()

        ESEARCHLIST_NUM = auto()

    # typedef void (CPathMeshFindDlg::*_CBOBJECT)(char*, RwV3d*, RwV3d*, RwV3d*, void*)

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    def OnInitDialog(self) -> "BOOL": ...

    # protected:  (we are all consenting adults here)
    def AddSearchList(self, pcName, pvPos) -> None: ...
    def OnSortData(self, _Index) -> "RwBool": ...
    def IsInString(self, pSrc, pCmp) -> "RwBool": ...

    def GetPathEngineMeshName(self, pName, vecNaviMesh, vecObsMesh) -> None: ...

    def GetWorldObject(self, iFieldIdx, cbObject, pData) -> None: ...
    def SearchRot(self, pName, pvScale, pvRot, pvPos, pData) -> None: ...
    def SearchArea(self, pName, pvScale, pvRot, pvPos, pData) -> None: ...
    def ObsException(self, pName, pvScale, pvRot, pvPos, pData) -> None: ...

    def SetClmupTransform(self, pRpClump, pvScale, pvRot, pvPos) -> None: ...
    def CalcClmupBoundingSphere(self, pRpClump, pRwSphere) -> None: ...
    def BuildClmupConvexHull(self, pRpClump, vecResult) -> None: ...

    def GenObsException(self, mapPE, vecConvexHull) -> None: ...

    def SetPathEngineTileProperty(self, vPos, fHeight, mapPE) -> None: ...
    def GenPathEngineTilePropertyFromImage(self, iSectorIdx, pRwImage, mapPE) -> None: ...

    def IsInConvexHull(self, vPos, vecConvexHull) -> "RwBool": ...

    # public:  (we are all consenting adults here)
    def OnBnClickedBtnPortal(self) -> "afx_msg void": ...
    def OnLvnColumnClickList(self, pNMHDR, pResult) -> "afx_msg void": ...

    # protected:  (we are all consenting adults here)
    #RwTexture*					m_pRwTexture;
    self.m_pRwImage: "RwImage" = None
    self.m_AscendingSortFlags = [None] * ESEARCHLIST_NUM  # was RwBool[ESEARCHLIST_NUM]
    self.m_vecExceptionList: "list" = None

    # protected:  (we are all consenting adults here)
    self.m_listSearch: "CListCtrl" = None

    self.m_BtnNaviMesh: "CButton" = None
    self.m_BtnObsMesh: "CButton" = None

    # public:  (we are all consenting adults here)

    def OnBnClickedBtnSearchRot(self) -> "afx_msg void": ...
    def OnBnClickedBtnSearchArea(self) -> "afx_msg void": ...
    def OnBnClickedBtnObsException(self) -> "afx_msg void": ...
    def OnBnClickedBtnImport(self) -> "afx_msg void": ...


#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #else

class CPathMeshFindDlg(CDialog, CNtlWorldFileMemAccessor):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum371(IntEnum):
        IDD = IDD_PATH_MESH_FIND

    class ESEARCHLIST(IntEnum):
        ESEARCHLIST_NAME = auto()
        ESEARCHLIST_POS_X = auto()
        ESEARCHLIST_POS_Y = auto()
        ESEARCHLIST_POS_Z = auto()

        ESEARCHLIST_NUM = auto()

    # typedef void (CPathMeshFindDlg::*_CBOBJECT)(char*, RwV3d*, RwV3d*, RwV3d*, void*)

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    def OnInitDialog(self) -> "BOOL": ...

    # protected:  (we are all consenting adults here)
    def AddSearchList(self, pcName, pvPos) -> None: ...
    def OnSortData(self, _Index) -> "RwBool": ...
    def IsInString(self, pSrc, pCmp) -> "RwBool": ...

    def GetPathEngineMeshName(self, pName, vecNaviMesh, vecObsMesh) -> None: ...

    def GetWorldObject(self, iFieldIdx, cbObject, pData) -> None: ...
    def SearchRot(self, pName, pvScale, pvRot, pvPos, pData) -> None: ...
    def SearchArea(self, pName, pvScale, pvRot, pvPos, pData) -> None: ...
    def ObsException(self, pName, pvScale, pvRot, pvPos, pData) -> None: ...

    def SetClmupTransform(self, pRpClump, pvScale, pvRot, pvPos) -> None: ...
    def CalcClmupBoundingSphere(self, pRpClump, pRwSphere) -> None: ...
    def BuildClmupConvexHull(self, pRpClump, vecResult) -> None: ...

    def GenObsException(self, mapPE, vecConvexHull) -> None: ...

    def SetPathEngineTileProperty(self, vPos, fHeight, mapPE) -> None: ...
    def GenPathEngineTilePropertyFromImage(self, iSectorIdx, pRwImage, mapPE) -> None: ...

    def IsInConvexHull(self, vPos, vecConvexHull) -> "RwBool": ...

    # public:  (we are all consenting adults here)
    def OnBnClickedBtnPortal(self) -> "afx_msg void": ...
    def OnLvnColumnClickList(self, pNMHDR, pResult) -> "afx_msg void": ...

    # protected:  (we are all consenting adults here)
    #RwTexture*					m_pRwTexture;
    self.m_pRwImage: "RwImage" = None
    self.m_AscendingSortFlags = [None] * ESEARCHLIST_NUM  # was RwBool[ESEARCHLIST_NUM]
    self.m_vecExceptionList: "list" = None

    # protected:  (we are all consenting adults here)
    self.m_listSearch: "CListCtrl" = None

    self.m_BtnNaviMesh: "CButton" = None
    self.m_BtnObsMesh: "CButton" = None

    # public:  (we are all consenting adults here)

    def OnBnClickedBtnSearchRot(self) -> "afx_msg void": ...
    def OnBnClickedBtnSearchArea(self) -> "afx_msg void": ...
    def OnBnClickedBtnObsException(self) -> "afx_msg void": ...
    def OnBnClickedBtnImport(self) -> "afx_msg void": ...

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #endif
