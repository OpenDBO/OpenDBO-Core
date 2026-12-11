# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DBCRewardGUI.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DBCRewardGUI.h` (155 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from ButtonList import *  # noqa: F403 (it is fine)
from DragonBallRewardTable import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)
from SkillTable import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)
from DragonBallTable import *  # noqa: F403 (it is fine)
from DragonBallRewardTable import *  # noqa: F403 (it is fine)

CTextTable = object  # forward declaration (python: "what is a forward declaration")
CNtlWorldConceptDBC = object  # forward declaration (python: "what is a forward declaration")

REWARD_LIST_MAX_VISIBLE = 4

#/ 보상 GUI 상태
class ERewardUIStatus(IntEnum):
    E_REWARD_STATUS_SELECT = auto()  #/< 보상 선택 단계
    E_REWARD_STATUS_CONFIRM = auto()  #/< 보상 확인 단계


#/ 보상 항목들의 트리 구조를 구성하는 노드
@dataclass  # was a struct
class SRewardItem:
    self.pData: "sDRAGONBALL_REWARD_TBLDAT" = None  #/< Reward Table Data
    self.pParent: "SRewardItem" = None
    list itemChild  #/< 자식 아이템들

    def __init__(self):
        pData = None
        pParent = None
    def __del__(self):
        for each(SRewardItem* pItem in itemChild)
            NTL_DELETE(pItem)


#
# \ingroup Client
# \brief 용신 소환후 소원보상 GUI
# \date 2007-06-24
# \author agebreak
class CDBCRewardGUI(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __init__(self, pName): ...
    def __del__(self): ...

    def Init(self) -> "VOID": ...
    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...
    def Update(self, fElapsed) -> "VOID": ...
    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    # Event
    def HandleEvents(self, pMsg) -> "VOID": ...

    # 싱글톤 생성/제거
    def CreateInstance(self) -> None: ...
    def DeleteInstance(self) -> None: ...

    def AdjustDialog(self) -> "VOID": ...  #/< 다이얼로그 위치를 정렬

    # protected:  (we are all consenting adults here)
    # CallBack
    def OnClickBackBtn(self, pComponent) -> "VOID": ...
    def OnClickOkBtn(self, pComponent) -> "VOID": ...
    def OnClickCancelBtn(self, pComponent) -> "VOID": ...
    def OnPaint(self) -> "VOID": ...
    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...
    def OnScrollBarChanged(self, iValue) -> "VOID": ...
    def OnCaptureMouseDown(self, key) -> "VOID": ...
    def OnCaptureWheelMove(self, nFlag, sDelta, pos) -> "VOID": ...


    # 항목 선택 CallBack
    def OnCreateItem(self) -> "gui.CButton": ...
    def OnDestroyItem(self, pButton) -> None: ...
    def OnClickedItem(self, iIndex) -> None: ...


    def SetStatus(self, eStatus) -> "VOID": ...  #/< 보상창 UI의 현재 상태를 설정한다.

    def ShowList(self, pItem, nPos) -> None: ...
    def CreateRewardTree(self, pParent, nDepth) -> None: ...  #/< 보상 데이터들을 트리로 구축한다.
    def ShowItemInfo(self, pItem) -> None: ...  #/< 보상 아이템 정보를 표시한다.
    def UnLockDragonBall(self) -> None: ...  #/< Lock을건 드래곤볼들을 모두 UnLock한다.
    def IsExistSkill(self, nTblIdx) -> "RwBool": ...  #/< 이미 가지고 있는 스킬인지 확인한다.

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CDBCRewardGUI" = None  #/< 싱글톤 인스턴스 객체

    self.m_pBuf = [None] * 20  # was WCHAR[20]
    self.m_bDisplayHurryUp: "RwBool" = None  #/< 시간이 없다라는 메시지를 표시했는지 유무 플래그
    self.m_bDelete: "RwBool" = None  #/< 삭제할지 여부 플래그
    self.m_nDepthIdx: "DWORD" = None  #/< 선택 항목 깊이의 인덱스 값
    self.m_nPrevDepthIdx: "DWORD" = None  #/< 이전 항목 깊이의 인덱스 값
    self.m_nBtnCount: "RwInt32" = None  #/< 버튼 생성 갯수

    self.m_pDBRewardTextTable: "CTextTable" = None  #/< 보상 관련 텍스트 테이블
    self.m_pDragonBallTable: "CDragonBallTable" = None  #/< 드래곤볼 테이블
    self.m_pDragonBallRewardTable: "CDragonBallRewardTable" = None  #/< 보상 테이블

    self.m_RewardItemRoot: "SRewardItem" = None  #/< 보상 아이템 트리의 루트 노드
    self.m_pPrevItem: "SRewardItem" = None  #/< 한단계전의 트리 노드
    self.m_pRewardItem: "SRewardItem" = None  #/< 최종 보상 아이템
    self.m_pRewardItemTblData: "sTBLDAT" = None  #/< 보상 아이템의 테이블 데이터

    self.m_pWorldConceptDBC: "CNtlWorldConceptDBC" = None  #/< DBC Concept 컨트롤러


    # gui
    self.m_pPnlSelectMenu: "gui.CPanel" = None
    self.m_pPnlSelectItem: "gui.CPanel" = None
    self.m_pBtnBack: "gui.CButton" = None
    self.m_pBtnOK: "gui.CButton" = None
    self.m_pBtnCancel: "gui.CButton" = None
    self.m_pSttTime: "gui.CStaticBox" = None
    self.m_pSttItemName: "gui.CStaticBox" = None
    self.m_pSttItemText: "gui.CStaticBox" = None
    self.m_pScrollBar: "gui.CScrollBar" = None
    self.m_sufItem: "CSurfaceGui" = None  #/< 아이템의 Icon을 표시할 Surface

    CButtonList<CDBCRewardGUI, SRewardItem*> m_ButtonList  #/< 항목 버튼 리슽

    # slot
    self.m_slotClickExitBtn: "gui.CSlot" = None
    self.m_slotClickBackBtn: "gui.CSlot" = None
    self.m_slotClickOKBtn: "gui.CSlot" = None
    self.m_slotClickCancelBtn: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None
    self.m_slotSliderMove: "gui.CSlot" = None
    self.m_slotSliderChanged: "gui.CSlot" = None
    self.m_slotCaptureMouseDown: "gui.CSlot" = None
    self.m_slotListWheelMove = [None] * REWARD_LIST_MAX_VISIBLE  # was gui.CSlot[REWARD_LIST_MAX_VISIBLE]
