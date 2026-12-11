# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/OptionBase.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/OptionBase.cpp` (247 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from CEventHandler import *  # noqa: F403 (it is fine)

#/ Sound
from GuiSoundDefine import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# framework
from NtlApplication import *  # noqa: F403 (it is fine)

# dbo
from DialogManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)

# Option
from OptionBase import *  # noqa: F403 (it is fine)
from OptionWindowGui import *  # noqa: F403 (it is fine)


#//////////////////////////////////////////////////////////////////////////////
# Class : COptionBase
#//////////////////////////////////////////////////////////////////////////////

def __init__(self, m_iNumVisible):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, pOptionWindow) -> "RwBool":
    NTL_FUNCTION("COptionBase::Create")
    m_pOptionWindow = pOptionWindow
    m_pScrollBar = pOptionWindow.GetScrollBar()
    m_iNumVisible = dOPTION_VIRTUAL_NUM
    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("COptionBase::Destroy")
    NTL_RETURNVOID()

def Show(self, bShow) -> None:
    if bShow:
        Show()
        Update()
    else:
        Hide()

def Show(self) -> None:
    iMax = m_iNumOption - m_iNumVisible
    SetScrollBarRange(0, (iMax > 0 ? iMax : 0))
    SetScrollBarValue(0)

    for i in range(0, m_vecComponent.size()):
        vecComponent = m_vecComponent.at(i)
        if vecComponent.size() > 0:
            ((gui.CStaticBox*)vecComponent.at(0)).SetText(m_vecOptionName[i])
            ((gui.CStaticBox*)vecComponent.at(0)).SetToolTip(m_vecToolTipName[i])

def Hide(self) -> None:
    for i in range(0, m_vecComponent.size()):
        vecComponent = m_vecComponent.at(i)
        for j in range(0, vecComponent.size()):
            SetComponentPos(-1, vecComponent.at(j))

def Update(self) -> None:
    iOffset = GetScrollBarValue()
    iShow = 0
    for i in range(0, m_vecComponent.size()):
        vecComponent = m_vecComponent.at(i)
        iOffsetRe = i - iOffset

        if iOffsetRe > 0:
            if iShow += 1 >= m_iNumVisible:
                iOffsetRe = -1

        for j in range(0, vecComponent.size()):
            SetComponentPos(iOffsetRe, vecComponent.at(j))

def SetComponentGroup(self, nIndex, pName, *args) -> None:
    if nIndex >= m_iNumOption:
        m_iNumOption = nIndex + 1
        m_vecComponent.resize(m_iNumOption)
        m_vecOptionName.resize(m_iNumOption)

    ap: "va_list" = None
    va_start(ap, pName)

    vecComponent: "COMPONENTVEC" = None
    while True:
        pComponent = va_arg(ap, gui.CComponent*)
        if pComponent == None:
            break
        vecComponent.push_back(pComponent)

    m_vecOptionName[nIndex] = pName
    m_vecComponent[nIndex] = vecComponent
    va_end(ap)

def SetComponentGroup(self, nIndex, pName, pToolTip, *args) -> None:
    if nIndex >= m_iNumOption:
        m_iNumOption = nIndex + 1
        m_vecComponent.resize(m_iNumOption)
        m_vecOptionName.resize(m_iNumOption)
        m_vecToolTipName.resize(m_iNumOption)

    ap: "va_list" = None
    va_start(ap, pToolTip)

    vecComponent: "COMPONENTVEC" = None
    while True:
        pComponent = va_arg(ap, gui.CComponent*)
        if pComponent == None:
            break
        vecComponent.push_back(pComponent)

    m_vecOptionName[nIndex] = pName
    m_vecToolTipName[nIndex] = pToolTip
    m_vecComponent[nIndex] = vecComponent
    va_end(ap)
def SetComponentOnOff(self, pOnOff, pOnComponent, pOffComponent, bOn) -> None:
    pOnComponent.SetText(GetDisplayStringManager().GetString("DST_OPTION_RADIO_ON"))
    pOffComponent.SetText(GetDisplayStringManager().GetString("DST_OPTION_RADIO_OFF"))

    pOnOff.pOnComponent = pOnComponent
    pOnOff.pOffComponent = pOffComponent

    pOnOff.slotOnComponent = pOnComponent.SigToggled().Connect(self, COptionBase.OnOnOffToggled)
    pOnOff.slotOffComponent = pOffComponent.SigToggled().Connect(self, COptionBase.OnOnOffToggled)

    m_mapOnOff[pOnComponent] = pOnOff
    m_mapOnOff[pOffComponent] = pOnOff

    SetOnOff(pOnOff, bOn)

def SetOnOff(self, pOnOff, bOn) -> None:
    pDown = None
    pUp = None

    if bOn:
        pDown = pOnOff.pOnComponent
        pUp = pOnOff.pOffComponent

    else:
        pDown = pOnOff.pOffComponent
        pUp = pOnOff.pOnComponent


    pUp.SetDown(False)
    pUp.Enable(True)
    pDown.SetDown(True)
    pDown.Enable(False)

    pOnOff.bValue = bOn

def OnOnOffToggled(self, pComponent, bToggled) -> None:
    it = m_mapOnOff.find(pComponent)
    if it != m_mapOnOff.end() and bToggled:
        pOnOff = it.second
        SetOnOff(pOnOff, (pOnOff.pOnComponent == pComponent))

def OnListToggled(self, bToggled, pComponent) -> None:
    if bToggled:
        pComponent.GetParent().SetHeight(dOPTION_VIRTUAL_HEIGHT_EX)
        pComponent.GetParent().Raise()
    else:
        pComponent.GetParent().SetHeight(dOPTION_VIRTUAL_HEIGHT)
        pComponent.GetParent().Lower()

def GetComponent(self, str) -> "gui.CComponent":
    return m_pOptionWindow.GetComponent(str)

def SetComponentPos(self, iPos, pCompnent) -> None:
    m_pOptionWindow.SetComponentPos(iPos, pCompnent)
