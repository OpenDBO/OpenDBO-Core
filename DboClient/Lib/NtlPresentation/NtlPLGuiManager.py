# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLGuiManager.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLGuiManager.cpp` (449 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlProfiler import *  # noqa: F403 (it is fine)

# gui
from gui_renderer import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)
from NtlPLGuiGroup import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)




def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pGuiGroup(NULL)
    m_pResMgr = 0
    m_pSurMgr = 0
    m_pCompMgr = 0
    m_pGuiMgr = 0
    m_hListener.m_nHandle = -1

    m_bRender = True

def __del__(self):
    pass  # TODO(snake): port the rest of this


def GetInstance(self) -> "CNtlPLGuiManager":
    Instance: "CNtlPLGuiManager" = None
    return &Instance

def Create(self, iWidth, iHeight) -> "RwBool":
    NTL_FUNCTION("CNtlPLGuiManager::Create")

    m_pResMgr = NTL_NEW gui.CResourceManager
    m_pSurMgr = NTL_NEW gui.CSurfaceManager(m_pResMgr)
    m_pCompMgr = NTL_NEW gui.CComponentManager
    m_pGuiMgr = NTL_NEW gui.CGUIManager(CRectangle(0, 0, iWidth, iHeight))

    m_hListener = CEventListener_Win32.AddListener (m_pGuiMgr ,gui.CGUIManager.Win32EventProc)

    NTL_RETURN(True)

def Destroy(self) -> None:
    # Walk a private copy: a deleted CNtlPLGui removes itself from m_mapGui
    # (RemoveGuiByPointer), so the map can change while the GUIs are deleted.
    guis: "MapGui" = None
    guis.swap(m_mapGui)
    for i in :iterator it = guis.begin(); it != guis.end(); it += 1:
        pGui = (*it).second
        if not pGui:
            continue
        pGui.Destroy()
        NTL_DELETE(pGui)

    RemoveAllUpdateBeforeFunc()
    RemoveAllUpdateFunc()

    if m_pGuiMgr:
        NTL_DELETE(m_pGuiMgr)

    if m_pCompMgr:
        NTL_DELETE(m_pCompMgr)

    if m_pSurMgr:
        NTL_DELETE(m_pSurMgr)

    if m_pResMgr:
        NTL_DELETE(m_pResMgr)

    # 여기는 더 점검을 해 봐야 한다...
    # 왜 이렇게 만들었쥐? 이해가 안되네... 내가 하고서리...;;
    CEventListener_Win32.RemoveAll()

    #
    # if(m_hListener.m_nHandle >= 0)
    # {
    # CEventListener_Win32::RemoveListener (m_hListener);
    # m_hListener.m_nHandle = -1;
    # }

def Update(self, fElapsed) -> None:
    def NTL_SPROFILE(Update):

        CEventTimer.KeepAlive()

    it: "MapUpdateGui.iterator" = None

    if not m_mapRemoveUpdateGui.empty():
        deleteit: "MapUpdateGui.iterator" = None

        for it in range(m_mapRemoveUpdateGui.begin(), m_mapRemoveUpdateGui.end()):
            deleteit = m_mapUpdateGui.find( (*it).first )
            if deleteit != m_mapUpdateGui.end():
                m_mapUpdateGui.erase( deleteit )

        m_mapRemoveUpdateGui.clear()

    for it in range(m_mapUpdateGui.begin(), m_mapUpdateGui.end()):
        # removed during this frame (maybe deleted already), dropped on the next one
        if (*it).second <= 0:
            continue

        (*it).first.Update( fElapsed )

    def NTL_EPROFILE():
        pass  # TODO(snake): port the rest of this

    def UpdateBeforeCamera(self, fElapsed) -> None:
        it: "MapUpdateGui.iterator" = None

        if not m_mapRemoveUpdateBeforeGui.empty():
            deleteit: "MapUpdateGui.iterator" = None

            for it in range(m_mapRemoveUpdateBeforeGui.begin(), m_mapRemoveUpdateBeforeGui.end()):
                deleteit = m_mapUpdateBeforeGui.find( (*it).first )
                if deleteit != m_mapUpdateBeforeGui.end():
                    m_mapUpdateBeforeGui.erase( deleteit )

            m_mapRemoveUpdateBeforeGui.clear()

        for it in range(m_mapUpdateBeforeGui.begin(), m_mapUpdateBeforeGui.end()):
            # removed during this frame (maybe deleted already), dropped on the next one
            if (*it).second <= 0:
                continue

            (*it).first.UpdateBeforeCamera( fElapsed )

def Render(self) -> None:
    def NTL_SPROFILE(Render):

        if not m_bRender:
            def NTL_RPROFILE_VOID():
                pass  # TODO(snake): port the rest of this

        g_GuiRenderer.ResetRender()

    if m_pGuiMgr:
        m_pGuiMgr.Show()

    g_GuiRenderer.Render()

    def NTL_EPROFILE():
        pass  # TODO(snake): port the rest of this

    def PostRender(self) -> None:
        pass  # TODO(snake): port the rest of this

def FindPLGui(self, pName) -> "CNtlPLGui":
    it = m_mapGui.find(pName)
    if it == m_mapGui.end():
        return None

    return (*it).second

def LoadUserOption(self, s) -> "RwBool":
    # gui total size
    iGuiSize: "RwInt32" = None
    s >> iGuiSize

    # gui
    CNtlSerializer gui_s(iGuiSize, iGuiSize/10)
    s.Out(gui_s, iGuiSize)

    # gui unit
    RwInt32 iPLGuiNameLen, iUnitSize
    chName = [None] * 64  # was RwChar[64]
    pPLGui: "CNtlPLGui" = None

    CNtlSerializer unit_s(256, 128)

    while 1:
        if gui_s.IsEmpty():
            break

        # pl gui name
        memset(chName, 0, 64)
        gui_s >> iPLGuiNameLen
        gui_s.Out(chName, iPLGuiNameLen)

        gui_s >> iUnitSize
        unit_s.Refresh()
        gui_s.Out(unit_s, iUnitSize)

        # PL gui를 찾는다.
        pPLGui = FindPLGui(chName)
        if pPLGui:
            if not pPLGui.LoadUserOption(unit_s):
                return False

    return True

def SaveUserOption(self, s) -> "RwBool":
    CNtlSerializer gui_s(1024*10, 1024*5)
    CNtlSerializer unit_s(256, 128)

    pPLGui: "CNtlPLGui" = None
    it: "MapGui.iterator" = None

    for it in range(m_mapGui.begin(), m_mapGui.end()):
        pPLGui = (*it).second
        if pPLGui.IsEnableSerialize():
            unit_s.Refresh()

            iUnitNameSize = strlen(pPLGui.GetName())
            NTL_ASSERT(iUnitNameSize != 0, "CNtlPLGuiManager::SaveUserOption => PLGui name is null !!!")

            # unit 이름.
            gui_s << iUnitNameSize
            gui_s << pPLGui.GetName()

            pPLGui.SaveUserOption(unit_s)

            # unit data
            gui_s << unit_s.GetDataSize()
            gui_s.In(unit_s.GetData(), unit_s.GetDataSize())

    s << gui_s.GetDataSize()
    s.In(gui_s.GetData(), gui_s.GetDataSize())

    return True

def AddGui(self, pGui) -> None:
    i = 0
    buf = [ 0, ]
    it: "MapGui.iterator" = None
    strcpy_s( buf, 256, pGui.GetName() )

    while 1:
        if not FindPLGui( buf ):
            pGui.SetName( buf )
            break

        sprintf( buf, "%s_%d", pGui.GetName(), i )
        i += 1

    m_mapGui[buf] = pGui

def RemoveGui(self, pGui) -> None:
    it: "MapGui.iterator" = None
    pName = pGui.GetName()
    it = m_mapGui.find(pName)
    if it == m_mapGui.end():
        return

    m_mapGui.erase(it)

def RemoveGuiByPointer(self, pGui) -> None:
    for i in :iterator it = m_mapGui.begin(); it != m_mapGui.end();:
        if (*it).second == pGui:
            it = m_mapGui.erase(it)
        else:
            it += 1

def AddUpdateFunc(self, pUpdateGui) -> None:
    nCount = 1

    it = m_mapRemoveUpdateGui.find( pUpdateGui )
    if it != m_mapRemoveUpdateGui.end():
        m_mapRemoveUpdateGui.erase( it )
        m_mapUpdateGui[pUpdateGui] = 1
    else:
        it = m_mapUpdateGui.find( pUpdateGui )
        if it == m_mapUpdateGui.end():
            m_mapUpdateGui[pUpdateGui] = 1
        else:
            nCount = ++(*it).second

def RemoveUpdateFunc(self, pUpdateGui) -> None:
    it = m_mapUpdateGui.find( pUpdateGui )
    if it == m_mapUpdateGui.end():
        return

    if --(*it).second <= 0:
        m_mapRemoveUpdateGui[pUpdateGui] = 0

def RemoveUpdateFuncWithoutRefCheck(self, pUpdateGui) -> None:
    it = m_mapUpdateGui.find( pUpdateGui )
    if it == m_mapUpdateGui.end():
        return

    (*it).second = 0
    m_mapRemoveUpdateGui[pUpdateGui] = 0

def RemoveAllUpdateFunc(self, arg1) -> None:
    m_mapUpdateGui.clear()
    m_mapRemoveUpdateGui.clear()

def AddUpdateBeforeFunc(self, pUpdateGui) -> None:
    nCount = 1

    it = m_mapRemoveUpdateBeforeGui.find( pUpdateGui )
    if it != m_mapRemoveUpdateBeforeGui.end():
        m_mapRemoveUpdateBeforeGui.erase( it )
        m_mapUpdateBeforeGui[pUpdateGui] = 1
    else:
        it = m_mapUpdateBeforeGui.find( pUpdateGui )
        if it == m_mapUpdateBeforeGui.end():
            m_mapUpdateBeforeGui[pUpdateGui] = 1
        else:
            nCount = ++(*it).second

def RemoveUpdateBeforeFunc(self, pUpdateGui) -> None:
    it = m_mapUpdateBeforeGui.find( pUpdateGui )
    if it == m_mapUpdateBeforeGui.end():
        return

    if --(*it).second <= 0:
        m_mapRemoveUpdateBeforeGui[pUpdateGui] = 0

def RemoveUpdateBeforeFuncWithoutRefCheck(self, pUpdateGui) -> None:
    it = m_mapUpdateBeforeGui.find( pUpdateGui )
    if it == m_mapUpdateBeforeGui.end():
        return

    (*it).second = 0
    m_mapRemoveUpdateBeforeGui[pUpdateGui] = 0

def RemoveAllUpdateBeforeFunc(self, arg1) -> None:
    m_mapUpdateBeforeGui.clear()
    m_mapRemoveUpdateBeforeGui.clear()


def IsGuiFocus(self) -> "RwBool":
    if m_pGuiMgr == None or ( m_pGuiMgr.GetFocus() == None or m_pGuiMgr.GetFocus() == m_pGuiMgr ) and ( m_pGuiMgr.GetCapturedMouse() == None or m_pGuiMgr.GetCapturedMouse() == m_pGuiMgr ) and ( m_pGuiMgr.GetMouseOver() == None or m_pGuiMgr.GetMouseOver() == m_pGuiMgr ):
        return False

    return True

def RenderEnable(self, bRender=True*/) -> None:
    m_bRender = bRender

def CreatePLGuiGroup(self) -> None:
    m_pGuiGroup = NTL_NEW CNtlPLGuiGroup
    if not m_pGuiGroup.Create():
        NTL_DELETE(m_pGuiGroup)

def DestroyPLGuiGroup(self) -> None:
    if m_pGuiGroup:
        m_pGuiGroup.Destroy()
        NTL_DELETE(m_pGuiGroup)
