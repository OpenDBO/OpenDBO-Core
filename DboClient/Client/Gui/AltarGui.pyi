# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/AltarGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/AltarGui.h` (120 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)
from NtlDragonBall import *  # noqa: F403 (it is fine)

CNtlSobItem = object  # forward declaration (python: "what is a forward declaration")
CNtlWorldConceptDBC = object  # forward declaration (python: "what is a forward declaration")

#/ 드래곤볼 타입
class EDragonBallType(IntEnum):
    E_DRAGONBALL_NONE = auto()
    E_DRAGONBALL_1 = auto()
    E_DRAGONBALL_2 = auto()
    E_DRAGONBALL_3 = auto()
    E_DRAGONBALL_4 = auto()
    E_DRAGONBALL_5 = auto()
    E_DRAGONBALL_6 = auto()
    E_DRAGONBALL_7 = auto()

#/ 드래곤볼 슬롯 구조체
@dataclass  # was a struct
class DragonBallSlot:
    self.m_rt: "CRectangle" = None  #/< 드래곤볼 슬롯의 영역
    self.m_surface: "CSurfaceGui" = None  #/< 드래곤볼 슬롯의 서페이스 (텍스쳐 설정에 필요)
    self.m_eDBType: "EDragonBallType" = None  #/< 슬롯에 있는 드래곤볼 타입
    self.m_pSobItem: "CNtlSobItem" = None  #/< 슬롯에 있는 아이템의 포인터

    def __init__(self):
        m_eDBType = E_DRAGONBALL_NONE
        m_pSobItem = None


#
# \ingroup Client
# \brief 드래곤볼 용신 소환 제단 클릭시 나오는 GUI
# 드래곤볼 7개를 세팅하여 용신을 소환하기 위해서 사용한다.
# \date 2007-06-20
# \author agebreak
class CAltarGui(CNtlPLGui, RWS.CEventHandler):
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

    # Singleton create / remove function
    # Almost no GUI is generated, so you only need to create it.
    def CreateInstance(self) -> None: ...
    def DeleteInstance(self) -> None: ...

    # protected:  (we are all consenting adults here)
    # CallBack
    def OnClickExitBtn(self, pComponent) -> "VOID": ...
    def OnClickOKBtn(self, pComponent) -> "VOID": ...
    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnMouseDown(self, key) -> "VOID": ...
    def OnMouseUp(self, key) -> "VOID": ...
    def OnPaint(self) -> "VOID": ...
    def OnInputBoxGotFocus(self) -> "VOID": ...
    def OnInputBoxLostFocus(self) -> "VOID": ...
    def OnCaptureMouseDown(self, key) -> "VOID": ...


    def GetChildSlotIdx(self, nX, nY) -> "RwInt32": ...  #/< 마우스를 클릭할때 어떤 Slot에 해당하는지 계산한다.

    def SetDragonBallSlot(self, nSlotIdx, eDragonBallType) -> "VOID": ...  #/< 드래곤볼을 slot에 세팅한다.
    def RemoveDragonBallSlot(self, nSlotIdx) -> "VOID": ...  #/< 세팅한 드래곤볼을 slot으로부터 해제한다.
    def IsExistSameType(self, eType) -> "RwBool": ...  #/< 같은 타입(번호)의 드래곤볼이 이미 놓여있는지 체크한다.

    def SpawnDragon(self) -> "VOID": ...  #/< 용신 소환 연출을 실행한다.



    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CAltarGui" = None  #/< 싱글톤 인스턴스 객체

    self.m_pBtnExit: "gui.CButton" = None  #/< Exit 버튼
    self.m_pBtnOK: "gui.CButton" = None  #/< OK 버튼
    self.m_pInKeyword: "gui.CInputBox" = None  #/< 주문 인풋 박스
    self.m_pPnlInputBack: "gui.CPanel" = None  #/< 인풋 박스 배경
    self.m_apPnlLight = [None] * 7  # was gui.CPanel[7]  #/< 드래곤볼이 삽입되면 변경될 배경
    self.m_pStaticKeyword: "gui.CStaticBox" = None  #/< 주문 인풋 박스의 앞의 텍스트

    self.m_slotClickExitBtn: "gui.CSlot" = None
    self.m_slotClickOKBtn: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotMouseDown: "gui.CSlot" = None
    self.m_slotMouseUp: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotGotFocus: "gui.CSlot" = None
    self.m_slotLostFocus: "gui.CSlot" = None
    self.m_slotCaptureMouseDown: "gui.CSlot" = None

    DragonBallSlot m_DBSlot[DRAGON_BALL_TYPE_COUNT][NTL_ITEM_MAX_DRAGONBALL]  #/< 드래곤볼 아이콘을 표시할 슬롯
    self.m_nDBCount: "RwInt32" = None  #/< 현재 장착되어 있는 드래곤볼 Count
    self.m_bSpawnDragon: "RwBool" = None  #/< 용신을 소환했는지 여부
    self.m_bDelete: "RwBool" = None

    self.m_pWorldConceptDBC: "CNtlWorldConceptDBC" = None  #/< 드래곤볼 컬렉션 컨트롤러의 포인터
