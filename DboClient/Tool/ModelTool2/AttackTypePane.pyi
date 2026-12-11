# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/AttackTypePane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/AttackTypePane.h` (69 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)



# CAttackTypePane form view

class CAttackTypePane(CResizeFormView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # protected constructor used by dynamic creation
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    class AnonymousEnum2220(IntEnum):
        IDD = IDD_ATTACKTYPEPANE
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    # #ifndef _WIN32_WCE
    def Dump(self, dc) -> None: ...
    # #endif
    # #endif

    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CAttackTypePane":
        return m_pInstance

    def SetAnimEventData(self, pAnimData) -> None: ...

    # protected:  (we are all consenting adults here)
    def SetEnable(self, bEnable) -> None: ...
    def ChangeDamage(self, nIndex) -> None: ...  #/< 데미지르 변경한다.

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CAttackTypePane" = None
    self.m_edDamage = [None] * MAX_HIT_EVENT_COUNT  # was CEdit[MAX_HIT_EVENT_COUNT]
    self.m_raPhysical: "CButton" = None
    self.m_raEnergy: "CButton" = None

    self.m_vEventAnimHit = [None] * MAX_HIT_EVENT_COUNT  # was SEventAnimHit[MAX_HIT_EVENT_COUNT]  #/< Hit Event

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def OnBnClickedRaPhysical(self) -> "afx_msg void": ...
    def OnBnClickedRaEnergy(self) -> "afx_msg void": ...
    def OnEnChangeEdDamage00(self) -> "afx_msg void": ...
    def OnEnChangeEdDamage01(self) -> "afx_msg void": ...
    def OnEnChangeEdDamage02(self) -> "afx_msg void": ...
    def OnEnChangeEdDamage03(self) -> "afx_msg void": ...
    def OnEnChangeEdDamage04(self) -> "afx_msg void": ...
    def OnEnChangeEdDamage05(self) -> "afx_msg void": ...
    def OnEnChangeEdDamage06(self) -> "afx_msg void": ...
    def OnEnChangeEdDamage07(self) -> "afx_msg void": ...
    def OnEnChangeEdDamage08(self) -> "afx_msg void": ...
    def OnEnChangeEdDamage09(self) -> "afx_msg void": ...
    def OnEnChangeEdDamage10(self) -> "afx_msg void": ...
    def OnEnChangeEdDamage11(self) -> "afx_msg void": ...
    def OnEnChangeEdDamage12(self) -> "afx_msg void": ...
    def OnEnChangeEdDamage13(self) -> "afx_msg void": ...
    def OnEnChangeEdDamage14(self) -> "afx_msg void": ...
    def OnEnChangeEdDamage15(self) -> "afx_msg void": ...
