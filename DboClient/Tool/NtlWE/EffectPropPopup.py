# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/EffectPropPopup.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/EffectPropPopup.cpp` (127 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# EffenctPropPopup.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from EffectPropPopup import *  # noqa: F403 (it is fine)


# CEffectPropPopup 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CEffectPropPopup::IDD, pParent)
        def m_strVisibleDist(_T) -> ",":
            def m_strName(_T) -> ",":
                pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_EDIT_VISIBLE_DIST, m_strVisibleDist)
    DDX_Text(pDX, IDC_EDIT_NAME, m_strName)
    DDX_Control(pDX, IDC_MINIMAP_LAYER, m_cbMinimapLayer)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedOk):
        def ON_BN_CLICKED(arg0, OnBnClickedCancel):
            def END_MESSAGE_MAP():


                # CEffectPropPopup 메시지 처리기입니다.

                def OnInitDialog(self) -> "BOOL":
                    CDialog.OnInitDialog()

                    pEffect = dGETHDL().GetCurEffect()

                    if pEffect:
                        m_strVisibleDist.Format("%.2f", pEffect.GetVisibleCullingDistance())
                        m_strName.Format("%s", pEffect.GetName())

                        m_cbMinimapLayer.ResetContent()
                        m_cbMinimapLayer.AddString("LAYER_ONE")
                        m_cbMinimapLayer.AddString("LAYER_TWO")

                        m_cbMinimapLayer.SetCheck(0, pEffect.GetMinimapLayer() & NTL_PLEFLAG_MINIMAP_LAYER_ONE)
                        m_cbMinimapLayer.SetCheck(1, pEffect.GetMinimapLayer() & NTL_PLEFLAG_MINIMAP_LAYER_TWO)
                    else:
                        OnBnClickedCancel()

                    UpdateData(False)

                    return True

def PreTranslateMessage(self, pMsg) -> "BOOL":
    if pMsg.message == WM_KEYDOWN:
        match pMsg.wParam:
            case VK_ESCAPE:
                return True
                break
            case VK_RETURN:
                OnBnClickedOk()
                return True
                break
            case _:
                break

    return CDialog.PreTranslateMessage(pMsg)

def OnBnClickedOk(self) -> None:
    UpdateData(True)

    pEffect = dGETHDL().GetCurEffect()

    if pEffect:
        fVisibleDist = RwReal(.atof(m_strVisibleDist.GetBuffer(0)))
        CLAMP(fVisibleDist, 0, 512)
        pEffect.SetVisibleCullingDistance(fVisibleDist)

        uiMinimapLayer = 0x00000000
        if m_cbMinimapLayer.GetCheck(0):
            uiMinimapLayer |= NTL_PLEFLAG_MINIMAP_LAYER_ONE
        if m_cbMinimapLayer.GetCheck(1):
            uiMinimapLayer |= NTL_PLEFLAG_MINIMAP_LAYER_TWO
        pEffect.SetMinimapLayer(uiMinimapLayer)

    OnOK()

def OnBnClickedCancel(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    OnCancel()
