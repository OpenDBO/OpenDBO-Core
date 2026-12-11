# -*- coding: utf-8 -*-
"""
DboClient/Tool/MrPoPo/MPPGraphicPane.py

Python module, lovingly hand-ported from `DboClient/Tool/MrPoPo/MPPGraphicPane.cpp` (205 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# MPPGraphicPane.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from MrPoPo import *  # noqa: F403 (it is fine)
from MPPGraphicPane import *  # noqa: F403 (it is fine)
from MPPClientEvent import *  # noqa: F403 (it is fine)


# CMPPGraphicPane

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CFormView(CMPPGraphicPane::IDD)


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CFormView.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_TERRAIN_DIST, m_sdTerrainDist)
    DDX_Control(pDX, IDC_TERRAIN_SHADOW, m_btnTerrainShadow)
    DDX_Control(pDX, IDC_WATER_SPECULAR, m_btnWaterSpecular)
    DDX_Control(pDX, IDC_CHAR_EDGE, m_btnCharEdge)
    DDX_Control(pDX, IDC_CHAR_GRAY_COLOR, m_btnCharGrayColor)
    DDX_Control(pDX, IDC_EFFECT_LOWSPEC, m_btnLowSpecEffect)
    DDX_Control(pDX, IDC_EFFECT_PARTICLE_RATIO, m_sdPraticleRatio)
    DDX_Control(pDX, IDC_EFFECT_MESH, m_btnMeshEffect)
    DDX_Control(pDX, IDC_EFFECT_DECAL, m_btnDecalEffect)
    DDX_Control(pDX, IDC_CHAR_DIST, m_sldCharDist)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_NOTIFY(arg0, arg1, OnNMReleasedcaptureTerrainDist):
        def ON_BN_CLICKED(arg0, OnBnClickedTerrainShadow):
            def ON_BN_CLICKED(arg0, OnBnClickedWaterSpecular):
                def ON_BN_CLICKED(arg0, OnBnClickedCharEdge):
                    def ON_BN_CLICKED(arg0, OnBnClickedCharGrayColor):
                        def ON_BN_CLICKED(arg0, OnBnClickedEffectLowspec):
                            def ON_NOTIFY(arg0, arg1, OnNMReleasedcaptureEffectParticleRatio):
                                def ON_BN_CLICKED(arg0, OnBnClickedEffectMesh):
                                    def ON_BN_CLICKED(arg0, OnBnClickedEffectDecal):
                                        def ON_NOTIFY(arg0, arg1, OnNMReleasedcaptureCharDist):
                                            def END_MESSAGE_MAP():


                                                # CMPPGraphicPane 진단입니다.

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

    m_sdTerrainDist.SetRange(200, 512)
    m_sdTerrainDist.SetTicFreq(10)
    m_sdTerrainDist.SetPos(512)

    m_btnTerrainShadow.SetCheck(True)
    m_btnWaterSpecular.SetCheck(True)

    m_sldCharDist.SetRange(50, 150)
    m_sldCharDist.SetTicFreq(10)
    m_sldCharDist.SetPos(150)
    m_btnCharEdge.SetCheck(True)
    m_btnCharGrayColor.SetCheck(True)

    m_btnLowSpecEffect.SetCheck(False)
    m_sdPraticleRatio.SetRange(1, 10)
    m_sdPraticleRatio.SetTicFreq(10)
    m_sdPraticleRatio.SetPos(10)
    m_btnMeshEffect.SetCheck(True)
    m_btnDecalEffect.SetCheck(True)


# CMPPGraphicPane 메시지 처리기입니다.

#
#
# void CMPPGraphicPane::OnBnClickedTerrainShadow()
# {
# static BOOL bShadow = TRUE;
# bShadow = !bShadow;
#
# GetMPPClientEvent()->SendEvent(MSG_MRPOPO_SPEC_TERRAIN_SHADOW, bShadow);
# }
#
# void CMPPGraphicPane::OnBnClickedWaterSpecular()
# {
# static BOOL bSpecular = TRUE;
# bSpecular = !bSpecular;
#
# GetMPPClientEvent()->SendEvent(MSG_MRPOPO_SPEC_WATER_SPECULAR, bSpecular);
# }
#
# void CMPPGraphicPane::OnBnClickedCharEdge()
# {
# static BOOL bEdge = TRUE;
# bEdge = !bEdge;
#
# GetMPPClientEvent()->SendEvent(MSG_MRPOPO_SPEC_CHAR_EDGE, bEdge);
# }
#
# void CMPPGraphicPane::OnBnClickedEffect()
# {
# static BOOL bEffect = TRUE;
# bEffect = !bEffect;
#
# GetMPPClientEvent()->SendEvent(MSG_MRPOPO_SPEC_EFFECT, bEffect);
# }
#
# void CMPPGraphicPane::OnNMReleasedcaptureTerrainDist(NMHDR *pNMHDR, LRESULT *pResult)
# {
# GetMPPClientEvent()->SendEvent(MSG_MRPOPO_SPEC_TERRAIN_DIST, m_sdTerrainDist.GetPos());
#
# pResult = 0;
# }
#

def OnNMReleasedcaptureTerrainDist(self, pNMHDR, pResult) -> None:
    GetMPPClientEvent().SendEvent(MSG_MRPOPO_SPEC_TERRAIN_DIST, m_sdTerrainDist.GetPos())

    *pResult = 0


def OnBnClickedTerrainShadow(self) -> None:
    bCheck = m_btnTerrainShadow.GetCheck()
    GetMPPClientEvent().SendEvent(MSG_MRPOPO_SPEC_TERRAIN_SHADOW, bCheck)

def OnBnClickedWaterSpecular(self) -> None:
    bCheck = m_btnWaterSpecular.GetCheck()
    GetMPPClientEvent().SendEvent(MSG_MRPOPO_SPEC_WATER_SPECULAR, bCheck)

def OnBnClickedCharEdge(self) -> None:
    bCheck = m_btnCharEdge.GetCheck()
    GetMPPClientEvent().SendEvent(MSG_MRPOPO_SPEC_CHAR_EDGE, bCheck)

def OnBnClickedCharGrayColor(self) -> None:
    bCheck = m_btnCharGrayColor.GetCheck()
    GetMPPClientEvent().SendEvent(MSG_MRPOPO_SPEC_CHAR_GRAYCOLOR, bCheck)

def OnBnClickedEffectLowspec(self) -> None:
    bCheck = m_btnLowSpecEffect.GetCheck()
    GetMPPClientEvent().SendEvent(MSG_MRPOPO_SPEC_EFFECT, bCheck)

def OnNMReleasedcaptureEffectParticleRatio(self, pNMHDR, pResult) -> None:
    GetMPPClientEvent().SendEvent(MSG_MRPOPO_SPEC_EFFECT_PARTICLE_RATIO, m_sdPraticleRatio.GetPos())

    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    *pResult = 0

def OnBnClickedEffectMesh(self) -> None:
    bCheck = m_btnMeshEffect.GetCheck()
    GetMPPClientEvent().SendEvent(MSG_MRPOPO_SPEC_EFFECT_MESH, bCheck)

def OnBnClickedEffectDecal(self) -> None:
    bCheck = m_btnDecalEffect.GetCheck()
    GetMPPClientEvent().SendEvent(MSG_MRPOPO_SPEC_EFFECT_DECAL, bCheck)

def OnNMReleasedcaptureCharDist(self, pNMHDR, pResult) -> None:
    GetMPPClientEvent().SendEvent(MSG_MRPOPO_SPEC_CHAR_DIST, m_sldCharDist.GetPos())

    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    *pResult = 0
