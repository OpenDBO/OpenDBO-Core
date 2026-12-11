# -*- coding: utf-8 -*-
"""
DboClient/Tool/MrPoPo/MPPClientCheat.py

Python module, lovingly hand-ported from `DboClient/Tool/MrPoPo/MPPClientCheat.cpp` (154 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# MPPClientCheat.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from MrPoPo import *  # noqa: F403 (it is fine)
from MPPClientCheat import *  # noqa: F403 (it is fine)
from NtlMrPoPoMsg import *  # noqa: F403 (it is fine)
from MPPClientEvent import *  # noqa: F403 (it is fine)

# CMPPClientCheat

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CFormView(CMPPClientCheat::IDD)


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CFormView.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_ED_ELAPSED, m_edElapsed)
    DDX_Control(pDX, IDC_CB_DUMP, m_cbDump)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedBtElapsed):
        def ON_BN_CLICKED(arg0, OnBnClickedBtDumpConsole):
            def ON_BN_CLICKED(arg0, OnBnClickedBtDumpGui):
                def ON_BN_CLICKED(arg0, OnBnClickedBtDumpFile):
                    def ON_BN_CLICKED(arg0, OnBnClickedDumpTarget):
                        def ON_BN_CLICKED(arg0, OnBnClickedDumpReg):
                            def ON_BN_CLICKED(arg0, OnBnClickedDumpUnreg):
                                def ON_BN_CLICKED(arg0, OnBnClickedBtLowspecChar):
                                    def ON_BN_CLICKED(arg0, OnBnClickedBtLowspecEffect):
                                        def ON_BN_CLICKED(arg0, OnBnClickedBtLowspecMesh):
                                            def ON_BN_CLICKED(arg0, OnBnClickedBtLowspecDecal):
                                                def END_MESSAGE_MAP():


                                                    # CMPPClientCheat 진단입니다.

                                                    # #ifdef _DEBUG  (preprocessor? i barely know her)
                                                    def AssertValid(self) -> None:
                                                        CFormView.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CFormView.Dump(dc)
# #endif
# #endif //_DEBUG

def OnInitialUpdate(self) -> None:
    CFormView.OnInitialUpdate()

    m_cbDump.AddString(L"SELF")
    m_cbDump.AddString(L"TARGET")
    m_cbDump.SetItemData(0, MPP_DUMP_SELF)
    m_cbDump.SetItemData(1, MPP_DUMP_TARGET)

# CMPPClientCheat 메시지 처리기입니다.

def OnBnClickedBtElapsed(self) -> None:
    str: "CString" = None
    m_edElapsed.GetWindowText(str)

    GetMPPClientEvent().SendEvent(MSG_MRPOPO_ELAPSEDTIME_WEIGHT, Float2DWORD(str))

def OnBnClickedBtDumpConsole(self) -> None:
    bDumpConsole = False
    bDumpConsole = not bDumpConsole

    GetMPPClientEvent().SendEvent(MSG_MRPOPO_DUMP_TO_CONSOLE, bDumpConsole)

def OnBnClickedBtDumpGui(self) -> None:
    bDumpGui = False
    bDumpGui = not bDumpGui

    GetMPPClientEvent().SendEvent(MSG_MRPOPO_DUMP_TO_GUI, bDumpGui)

def OnBnClickedBtDumpFile(self) -> None:
    bDumpFile = False
    bDumpFile = not bDumpFile

    GetMPPClientEvent().SendEvent(MSG_MRPOPO_DUMP_TO_FILE, bDumpFile)

def OnBnClickedDumpTarget(self) -> None:
    nIndex = m_cbDump.GetItemData(m_cbDump.GetCurSel())

    GetMPPClientEvent().SendEvent(MSG_MRPOPO_DUMP, nIndex)

def OnBnClickedDumpReg(self) -> None:
    GetMPPClientEvent().SendEvent(MSG_MRPOPO_DUMP_REG, None)

def OnBnClickedDumpUnreg(self) -> None:
    GetMPPClientEvent().SendEvent(MSG_MRPOPO_DUMP_UNREG, None)

def OnBnClickedBtLowspecChar(self) -> None:
    bLowSpec = False
    bLowSpec = not bLowSpec

    GetMPPClientEvent().SendEvent(MSG_MRPOPO_LOWSPEC_CHAR, bLowSpec)

def OnBnClickedBtLowspecEffect(self) -> None:
    bLowSpec = False
    bLowSpec = not bLowSpec

    GetMPPClientEvent().SendEvent(MSG_MRPOPO_LOWSPEC_EFFECT, bLowSpec)

def OnBnClickedBtLowspecMesh(self) -> None:
    bRenderMesh = True
    bRenderMesh = not bRenderMesh

    GetMPPClientEvent().SendEvent(MSG_MRPOPO_RENDER_MESHSYSTEM, bRenderMesh)

def OnBnClickedBtLowspecDecal(self) -> None:
    bRenderDecal = True
    bRenderDecal = not bRenderDecal

    GetMPPClientEvent().SendEvent(MSG_MRPOPO_RENDER_DECALSYSTEM, bRenderDecal)
