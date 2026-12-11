# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/UpdateEventShortKey.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/UpdateEventShortKey.cpp` (319 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)

from NtlWE import *  # noqa: F403 (it is fine)
from NtlWEFrm import *  # noqa: F403 (it is fine)
from NtlWEDoc import *  # noqa: F403 (it is fine)

from NtlWEControlUi import *  # noqa: F403 (it is fine)
from NtlWEController import *  # noqa: F403 (it is fine)
from NtlWEAvatarController import *  # noqa: F403 (it is fine)

from NtlWorldSectorPVS import *  # noqa: F403 (it is fine)

from CameraAttrDlg import *  # noqa: F403 (it is fine)

from UpdateEventShortKey import *  # noqa: F403 (it is fine)

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def UpdateShortKey(self) -> None:
    match GetSceneManager().GetActiveWorldType():
        case AW_HEGITHFIELD:
            UpdateShortKeyOutdoor()
        break
        case AW_RWWORLD:
            UpdateShortKeyIndoor()
        break
    UpdateShortKeyOther()

def UpdateShortKeyIndoor(self) -> None:
    if dOKEY(DIK_NUMPAD1):
        (AfxGetMainWnd()).OnUiBlockguideline()
    elif dOKEY(DIK_NUMPAD2):
        (AfxGetMainWnd()).OnUiSectorguideline()
    elif dOKEY(DIK_NUMPAD3):
        (AfxGetMainWnd()).OnUiFieldguideline()
    elif dOKEY(DIK_NUMPAD4):
        (AfxGetMainWnd()).OnUiObjectwireframe()
    elif dOKEY(DIK_NUMPAD5):
        (AfxGetMainWnd()).OnUiObjectvisible()
    elif dKEY(DIK_NUMPADPLUS):
        CNtlPLGlobal.m_fIndoorPlaneHeight += 1.0
    elif dKEY(DIK_NUMPADMINUS):
        CNtlPLGlobal.m_fIndoorPlaneHeight -= 1.0

    if dOKEY(DIK_F1):
        ExecInfo: "SHELLEXECUTEINFO" = None
        ExecInfo.cbSize = len(SHELLEXECUTEINFO)
        ExecInfo.fMask = SEE_MASK_NOCLOSEPROCESS
        ExecInfo.hwnd = dGETFRM().GetSafeHwnd()
        ExecInfo.lpVerb = "open"
        ExecInfo.lpFile = "SABER.chm"
        ExecInfo.lpParameters = None

        strPath = dGET_WORLD_PARAM().CurWorkingFolderName
        strPath = strPath + "\\Tool\\SABER\\Help\\"
        ExecInfo.lpDirectory = strPath.GetBuffer(0)
        ExecInfo.nShow = SW_MAXIMIZE
        ExecInfo.hInstApp = AfxGetInstanceHandle()

        ShellExecuteEx(ExecInfo)
    elif dOKEY(DIK_F2):
        SetCursor(LoadCursor(None, IDC_ARROW))
        dGETFRM().OnPalettePerformanceOcclusion()
    elif dOKEY(DIK_F4):
        pass  # TODO(snake): port the rest of this
    elif dOKEY(DIK_F3):
        SetCursor(LoadCursor(None, IDC_ARROW))
        dGETFRM().OnPaletteSpawn()
    elif dOKEY(DIK_F5):
        SetCursor(LoadCursor(None, IDC_ARROW))
        dGETFRM().OnPaletteOrnament()
    elif dOKEY(DIK_F6):
        SetCursor(LoadCursor(None, IDC_ARROW))
        dGETFRM().OnWorldView()
    elif dOKEY(DIK_F7):
        SetCursor(LoadCursor(None, IDC_ARROW))
        dGETFRM().OnPaletteWater()
    elif dOKEY(DIK_F8):
        SetCursor(LoadCursor(None, IDC_ARROW))
        dGETFRM().OnPaletteShadow()
    elif dOKEY(DIK_F9):
        SetCursor(LoadCursor(None, IDC_ARROW))
        dGETFRM().OnPaletteEffect()
    elif dOKEY(DIK_F10):
        SetCursor(LoadCursor(None, IDC_ARROW))
        dGETFRM().OnPaletteGameproperty()
    elif dOKEY(DIK_F11):
        SetCursor(LoadCursor(None, IDC_ARROW))
        dGETFRM().OnPaletteSE()

def UpdateShortKeyOutdoor(self) -> None:
    if dOKEY(DIK_NUMPAD1):
        (AfxGetMainWnd()).OnObjectDisplaywireframe()
    elif dOKEY(DIK_NUMPAD2):
        (AfxGetMainWnd()).OnUiSectorguideline()
    elif dOKEY(DIK_NUMPAD3):
        (AfxGetMainWnd()).OnUiFieldguideline()
    elif dOKEY(DIK_NUMPAD4):
        (AfxGetMainWnd()).OnUiObjectwireframe()
    elif dOKEY(DIK_NUMPAD5):
        (AfxGetMainWnd()).OnUiObjectvisible()
    # Test
    elif dOKEY(DIK_NUMPAD7):
        if CNtlPLGlobal -= 1.m_iCurrentPVSLayer < -1:
            CNtlPLGlobal.m_iCurrentPVSLayer = -1
    elif dOKEY(DIK_NUMPAD8):
        CNtlPLGlobal.m_iCurrentPVSLayer = -1
    elif dOKEY(DIK_NUMPAD9):
        if CNtlPLGlobal += 1.m_iCurrentPVSLayer >= dPVS_LAYER_CNT:
            CNtlPLGlobal.m_iCurrentPVSLayer = dPVS_LAYER_CNT - 1

    if dOKEY(DIK_F1):
        ExecInfo: "SHELLEXECUTEINFO" = None
        ExecInfo.cbSize = len(SHELLEXECUTEINFO)
        ExecInfo.fMask = SEE_MASK_NOCLOSEPROCESS
        ExecInfo.hwnd = dGETFRM().GetSafeHwnd()
        ExecInfo.lpVerb = "open"
        ExecInfo.lpFile = "SABER.chm"
        ExecInfo.lpParameters = None

        strPath = dGET_WORLD_PARAM().CurWorkingFolderName
        strPath = strPath + "\\Tool\\SABER\\Help\\"
        ExecInfo.lpDirectory = strPath.GetBuffer(0)
        ExecInfo.nShow = SW_MAXIMIZE
        ExecInfo.hInstApp = AfxGetInstanceHandle()

        ShellExecuteEx(ExecInfo)
    elif dOKEY(DIK_F2):
        SetCursor(LoadCursor(None, IDC_ARROW))
        dGETFRM().OnPalettePerformanceSectorCull()
    elif dOKEY(DIK_F3):
        SetCursor(LoadCursor(None, IDC_ARROW))
        dGETFRM().OnPaletteSpawn()
    elif dOKEY(DIK_F4):
        SetCursor(LoadCursor(None, IDC_ARROW))
        dGETFRM().OnPaletteTerrain()
    elif dOKEY(DIK_F5):
        SetCursor(LoadCursor(None, IDC_ARROW))
        dGETFRM().OnPaletteOrnament()
    elif dOKEY(DIK_F6):
        SetCursor(LoadCursor(None, IDC_ARROW))
        dGETFRM().OnPaletteFieldmerge()
    elif dOKEY(DIK_F7):
        SetCursor(LoadCursor(None, IDC_ARROW))
        dGETFRM().OnPaletteWater()
    elif dOKEY(DIK_F8):
        SetCursor(LoadCursor(None, IDC_ARROW))
        dGETFRM().OnPaletteShadow()
    elif dOKEY(DIK_F9):
        SetCursor(LoadCursor(None, IDC_ARROW))
        dGETFRM().OnPaletteEffect()
    elif dOKEY(DIK_F10):
        SetCursor(LoadCursor(None, IDC_ARROW))
        dGETFRM().OnPaletteNormalmapproperty()
    elif dOKEY(DIK_F11):
        SetCursor(LoadCursor(None, IDC_ARROW))
        dGETFRM().OnPaletteSE()

def UpdateShortKeyOther(self) -> None:
    if dOKEY(DIK_H):
        dGET_WORLD_PARAM().FlgHeightValueShow = not dGET_WORLD_PARAM().FlgHeightValueShow
    elif dOKEY(DIK_NUMPADENTER):
        dGET_WORLD_PARAM().FlgObjInfoShow = not dGET_WORLD_PARAM().FlgObjInfoShow
        dGETHDL().m_pFieldName.Show(dGET_WORLD_PARAM().FlgObjInfoShow)
    elif dKEY(DIK_EQUALS):
        FlgClr = (dGET_WORLD_PARAM().ClrDayAndNight >> 16) - 1
        if FlgClr >= 0:
            dGET_WORLD_PARAM().ClrDayAndNight -= 0x00010101
        else:
            dGET_WORLD_PARAM().ClrDayAndNight = 0x00000000
    elif dKEY(DIK_MINUS):
        FlgClr = (dGET_WORLD_PARAM().ClrDayAndNight >> 16) + 1
        if FlgClr < 255:
            dGET_WORLD_PARAM().ClrDayAndNight += 0x00010101
        else:
            dGET_WORLD_PARAM().ClrDayAndNight = 0x00ffffff
    elif dOKEY(DIK_1):
        CNtlWeControlUi.GetInstance().SetActiveWeController(dGETAPP().GetInstance().GetNtlGameCamera())
        dGETFRM().m_pCameraPortal.SetCurCamMode(0)
    elif dOKEY(DIK_2):
        pFrame = RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)
        pMatrix = RwFrameGetMatrix(pFrame)

        if GetSceneManager().GetAvailablePos(pMatrix.pos):
            CNtlWeControlUi.GetInstance().SetActiveWeController(CNtlWeAvatarController.GetInstance())
            dGETFRM().m_pCameraPortal.SetCurCamMode(1)
        else:
            AfxMessageBox("You can't get third person view here.")
    elif dOKEY(DIK_3):
        CNtlWeControlUi.GetInstance().SetActiveWeController(dGETAPP().GetInstance().GetNtlTopCamera())
        dGETFRM().m_pCameraPortal.SetCurCamMode(2)
    # #ifdef _NTL_PROFILE_ENABLE  (preprocessor? i barely know her)
    elif dOKEY(DIK_TAB):
        bShowProfiler = False

        bShowProfiler = not bShowProfiler
        CNtlPLEventGenerator.ShowProfilerGui(bShowProfiler)
    # #endif
    elif dKEY(DIK_LCONTROL) and dKEY(DIK_LALT) and dKEY(DIK_BACKSPACE):
        dGETFRM().OnSaberTest()
    # 	else if(dOKEY(DIK_DIVIDE))
    # 	{
    # 		dGET_WORLD_PARAM()->LODEnable = !dGET_WORLD_PARAM()->LODEnable;
    # 	}
