# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/ActionListCtrl.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/ActionListCtrl.cpp` (1167 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ActionListCtrl.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from Venus import *  # noqa: F403 (it is fine)
from VenusFrame import *  # noqa: F403 (it is fine)
from ActionListCtrl import *  # noqa: F403 (it is fine)
from ..actionlistctrl import *  # noqa: F403 (it is fine)

from EffectEditLayer import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)

from NtlResourceParticleSystem import *  # noqa: F403 (it is fine)
from NtlResourceMeshSystem import *  # noqa: F403 (it is fine)

from ..venuspropertycontainer import *  # noqa: F403 (it is fine)
from ..venusvisualmanager import *  # noqa: F403 (it is fine)

from StringManager import *  # noqa: F403 (it is fine)

# CActionListCtrl
EFFECT_ACTION_STRING = ["Color", \
"TexCoords", \
"2DRotate", \
"Size", \
"Matrix", \
"Hurricane", \
"Orbit Point", \
"FadeOut", \
"UV Animation", \

"Emitter", \
"Multi Color", \
"Multi Size", \
"Multi RotateSize", \
"Multi TexCoords", \

"Multi Textures", \

"Spline Path", \

"PointList", \
"Circle", \
"Sphere", \
"Finish", \
"Trail"}

#IMPLEMENT_DYNAMIC(CActionListCtrl, CVenusGridCtrl)
def __init__(self):
    m_bListUpdate = True

def __del__(self):
    pass  # TODO(snake): port the rest of this


def BEGIN_MESSAGE_MAP(arg0, arg1):

    def ON_WM_CREATE():
        def ON_WM_CONTEXTMENU():
            def ON_COMMAND(arg0, arg1):
                def ON_COMMAND(arg0, arg1):
                    def ON_COMMAND(arg0, arg1):
                        def ON_COMMAND(arg0, arg1):
                            def ON_COMMAND(arg0, arg1):
                                def ON_COMMAND(arg0, arg1):
                                    def ON_COMMAND(arg0, arg1):
                                        def ON_COMMAND(arg0, arg1):
                                            def ON_COMMAND(arg0, arg1):
                                                def ON_COMMAND(arg0, arg1):
                                                    def ON_COMMAND(arg0, arg1):
                                                        def ON_COMMAND(arg0, arg1):
                                                            def ON_COMMAND(arg0, arg1):
                                                                def ON_COMMAND(arg0, arg1):
                                                                    def ON_NOTIFY_REFLECT(arg0, arg1):
                                                                        def ON_COMMAND(arg0, arg1):
                                                                            def ON_COMMAND(arg0, arg1):
                                                                                def ON_NOTIFY_REFLECT(arg0, arg1):
                                                                                    def ON_COMMAND(arg0, arg1):
                                                                                        def ON_COMMAND(arg0, arg1):
                                                                                            def ON_COMMAND(arg0, arg1):
                                                                                                def ON_WM_KEYDOWN():
                                                                                                    def ON_WM_KEYUP():
                                                                                                        def ON_COMMAND(arg0, arg1):
                                                                                                            def ON_COMMAND(arg0, arg1):
                                                                                                                def ON_COMMAND(arg0, arg1):
                                                                                                                    def ON_COMMAND(arg0, OnInsertEmitterFinish):
                                                                                                                        def ON_COMMAND(arg0, OnInsertEmitterTrail):
                                                                                                                            def ON_COMMAND(arg0, OnInsertEmitterUvanim):
                                                                                                                                def END_MESSAGE_MAP():



                                                                                                                                    # CActionListCtrl 메시지 처리기입니다.


                                                                                                                                    def OnCreate(self, lpCreateStruct) -> "int":
                                                                                                                                        if CVenusGridCtrl.OnCreate(lpCreateStruct) == -1:
                                                                                                                                            return -1

                                                                                                                                        # TODO:  여기에 특수화된 작성 코드를 추가합니다.
                                                                                                                                        if not m_image.Create(IDB_EFFECT_LIST_IMAGE,16,1,RGB(0, 255, 255)):
                                                                                                                                            return -1

                                                                                                                                        SetImageList(m_image, LVSIL_SMALL)
                                                                                                                                        pImageList = GetImageList(LVSIL_SMALL)
                                                                                                                                        if pImageList:
                                                                                                                                            ImageList_GetIconSize(pImageList.m_hImageList, m_cxImage, m_cyImage)
                                                                                                                                        else:
                                                                                                                                            return -1

                                                                                                                                        return 0


def InitializeGrid(self) -> None:
    #
    # ExtendedStyle support:
    # LVS_EX_TRACKSELECT
    # LVS_EX_GRIDLINES
    # LVS_EX_FLATSB
    # LVS_EX_CHECKBOXES
    # LVS_EX_FLATSB
    # all other ExStyles are not supported...buhhh and you call your self a windows-developer :(
    SetExtendedStyle(LVS_EX_GRIDLINES|LVS_EX_CHECKBOXES); LPTSTR lpszCols[] = [_T("Name"),0]; LV_COLUMN lvColumn; lvColumn.mask = LVCF_FMT | LVCF_WIDTH | LVCF_TEXT | LVCF_SUBITEM; lvColumn.fmt = LVCFMT_LEFT; lvColumn.cx = 250; lvColumn.pszText = lpszCols[0]; InsertColumn(0, lvColumn); ] void CActionListCtrl.OnContextMenu(CWnd* /*pWnd*/, CPoint point) [ if (CVenusVisualManager.GetInstance().m_pResourceSystem == None) return; CMenu menu; menu.CreatePopupMenu(); switch(CVenusVisualManager.GetInstance().m_pResourceSystem.GetSystemType()) [ case CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_PARTICLE: [ CNtlResourceParticleSystem* pParticleSystem = CVenusVisualManager.GetInstance().m_pResourceSystem; NTL_ASSERTE(pParticleSystem != None); if (not pParticleSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR)) menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_COLOR, "&Insert Emitter Color"); if (not pParticleSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTTEXCOORDS)) menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_TEXCOORDS, "&Insert Emitter TexCoords"); if (not pParticleSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRT2DROTATE)) menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_2DROTATE, "&Insert Emitter 2DRotate"); if (not pParticleSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE)) menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_SIZE, "&Insert Emitter Size"); if (not pParticleSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTMATRIX)) menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_MATRIX, "&Insert Emitter Matrix"); if (not pParticleSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTHURRICANE)) menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_HURRICANE, "&Insert Emitter Hurricane"); if (not pParticleSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTORBITPOINT)) menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_ORBITPOINT, "&Insert Emitter Orbit Point"); menu.AppendMenu(MF_SEPARATOR, 0, ""); if(not pParticleSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGTRAIL)) menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_TRAIL, "&Insert Emitter Trail"); menu.AppendMenu(MF_SEPARATOR, 0, ""); if (pParticleSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR) and not pParticleSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTICOLOR)) menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_MULTI_COLOR, "&Insert Emitter Multi Color"); if (pParticleSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTTEXCOORDS) and not pParticleSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTITEXCOORDS)) menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_MULTI_TEXCOORDS, "&Insert Emitter Multi TexCoords"); if (pParticleSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE) and not pParticleSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTISIZE)) menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_MULTI_SIZE, "&Insert Emitter Multi Size"); if (not pParticleSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTITEXTURES)) menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_MULTI_TEXTURES, "&Insert Emitter Multi Textures"); if (not pParticleSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGPRTEMITTER)) [ menu.AppendMenu(MF_SEPARATOR, 0, ""); menu.AppendMenu(MF_STRING, POPUP_INSERT_ATTACH_SYSTEM, "&Insert Sub Emitter"); ] if (pParticleSystem.m_nPathEmitterDataFlag == 0) [ menu.AppendMenu(MF_SEPARATOR, 0, ""); menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_SPLINE_PATH, "&Insert Spline Path"); ] if (pParticleSystem.m_nPointEmitterDataFlag == 0) [ menu.AppendMenu(MF_SEPARATOR, 0, ""); menu.AppendMenu(MF_STRING, POPUP_INSERT_POINT_EMITTER, "&Insert Point Emitter"); menu.AppendMenu(MF_STRING, POPUP_INSERT_CIRCLE_EMITTER, "&Insert Circle Emitter"); menu.AppendMenu(MF_STRING, POPUP_INSERT_SPHERE_EMITTER, "&Insert Sphere Emitter"); ] ] break; case CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_MESH: [ CNtlResourceMeshSystem* pMeshSystem = CVenusVisualManager.GetInstance().m_pResourceSystem
    NTL_ASSERTE(pMeshSystem != None)

    if not pMeshSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_COLOR, "&Insert Emitter Color")
    if not pMeshSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRT2DROTATE):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_2DROTATE, "&Insert Emitter Rotate")
    if not pMeshSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_SIZE, "&Insert Emitter Size")
    menu.AppendMenu(MF_SEPARATOR, 0, "")
    if not pMeshSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGTRAIL):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_TRAIL, "&Insert Emitter Trail")

    menu.AppendMenu(MF_SEPARATOR, 0, "")
    if pMeshSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR) and not pMeshSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTICOLOR):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_MULTI_COLOR, "&Insert Emitter Multi Color")
    if pMeshSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE) and not pMeshSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTISIZE):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_MULTI_SIZE, "&Insert Emitter Multi Size")
    if pMeshSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRT2DROTATE) and not pMeshSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTIROTATE):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_MULTI_ROTATE, "&Insert Emitter Multi Rotate")

    menu.AppendMenu(MF_SEPARATOR, 0, "")
    if not pMeshSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTFINISH):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_FINISH, "&Insert Emitter Finish")

    if pMeshSystem.m_nPathEmitterDataFlag == 0:
        menu.AppendMenu(MF_SEPARATOR, 0, "")
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_SPLINE_PATH, "&Insert Spline Path")
break
case CNtlResourceComponentSystem::
    RESOURCE_SYSTEMTYPE_BEAM:
        pass  # TODO(snake): port the rest of this
    pBeamSystem = CVenusVisualManager.GetInstance().m_pResourceSystem
    NTL_ASSERTE(pBeamSystem != None)

    if not pBeamSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_COLOR, "&Insert Emitter Color")
    if not pBeamSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_SIZE, "&Insert Emitter Size")
    if not pBeamSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTFADEOUT):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_FADE_OUT, "&Insert Emitter FadeOut")

    menu.AppendMenu(MF_SEPARATOR, 0, "")
    if pBeamSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR) and not pBeamSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTICOLOR):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_MULTI_COLOR, "&Insert Emitter Multi Color")
    if pBeamSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE) and not pBeamSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTISIZE):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_MULTI_SIZE, "&Insert Emitter Multi Size")
    if not pBeamSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTITEXTURES):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_MULTI_TEXTURES, "&Insert Emitter Multi Textures")

    menu.AppendMenu(MF_SEPARATOR, 0, "")
    if not pBeamSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTFINISH):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_FINISH, "&Insert Emitter Finish")
break
case CNtlResourceComponentSystem::
    RESOURCE_SYSTEMTYPE_HURRICANE:
        pass  # TODO(snake): port the rest of this
    pHurricaneSystem = CVenusVisualManager.GetInstance().m_pResourceSystem
    NTL_ASSERTE(pHurricaneSystem != None)

    if not pHurricaneSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_COLOR, "&Insert Emitter Color")
    if not pHurricaneSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_SIZE, "&Insert Emitter Size")

    menu.AppendMenu(MF_SEPARATOR, 0, "")
    if pHurricaneSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR) and not pHurricaneSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTICOLOR):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_MULTI_COLOR, "&Insert Emitter Multi Color")
    if pHurricaneSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE) and not pHurricaneSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTISIZE):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_MULTI_SIZE, "&Insert Emitter Multi Size")
    if not pHurricaneSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTITEXTURES):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_MULTI_TEXTURES, "&Insert Emitter Multi Textures")

    menu.AppendMenu(MF_SEPARATOR, 0, "")
    if not pHurricaneSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTFINISH):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_FINISH, "&Insert Emitter Finish")

break
case CNtlResourceComponentSystem::
    RESOURCE_SYSTEMTYPE_LIGHTNING:
        pass  # TODO(snake): port the rest of this
    pLightningSystem = CVenusVisualManager.GetInstance().m_pResourceSystem
    NTL_ASSERTE(pLightningSystem != None)

    if not pLightningSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_COLOR, "&Insert Emitter Color")
    if not pLightningSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_SIZE, "&Insert Emitter Size")

    menu.AppendMenu(MF_SEPARATOR, 0, "")
    if pLightningSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR) and not pLightningSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTICOLOR):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_MULTI_COLOR, "&Insert Emitter Multi Color")
    if pLightningSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE) and not pLightningSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTISIZE):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_MULTI_SIZE, "&Insert Emitter Multi Size")
    if not pLightningSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTITEXTURES):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_MULTI_TEXTURES, "&Insert Emitter Multi Textures")

    menu.AppendMenu(MF_SEPARATOR, 0, "")
    if not pLightningSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTFINISH):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_FINISH, "&Insert Emitter Finish")
break
case CNtlResourceComponentSystem::
    RESOURCE_SYSTEMTYPE_DECAL:
        pass  # TODO(snake): port the rest of this
    pDecalSystem = CVenusVisualManager.GetInstance().m_pResourceSystem
    NTL_ASSERTE(pDecalSystem != None)


    if not pDecalSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_COLOR, "&Insert Emitter Color")
    if not pDecalSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRT2DROTATE):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_2DROTATE, "&Insert Emitter Rotate")
    if not pDecalSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_SIZE, "&Insert Emitter Size")
    if not pDecalSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGUVANIM):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_UVANIM, "&Insert UV Animation")

    menu.AppendMenu(MF_SEPARATOR, 0, "")
    if pDecalSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR) and not pDecalSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTICOLOR):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_MULTI_COLOR, "&Insert Emitter Multi Color")
    if pDecalSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE) and not pDecalSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTISIZE):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_MULTI_SIZE, "&Insert Emitter Multi Size")
    if not pDecalSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTITEXTURES):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_MULTI_TEXTURES, "&Insert Emitter Multi Textures")
break
case CNtlResourceComponentSystem::
    RESOURCE_SYSTEMTYPE_POST_EFFECT:
        pass  # TODO(snake): port the rest of this
    pPostEfefctSystem = CVenusVisualManager.GetInstance().m_pResourceSystem
    NTL_ASSERTE(pPostEfefctSystem != None)

    if not pPostEfefctSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_COLOR, "&Insert Emitter Color")
    elif not pPostEfefctSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTICOLOR):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_MULTI_COLOR, "&Insert Emitter Multi Color")

    if not pPostEfefctSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTITEXTURES):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_MULTI_TEXTURES, "&Insert Emitter Multi Textures")
break
case CNtlResourceComponentSystem::
    RESOURCE_SYSTEMTYPE_LINE:
        pass  # TODO(snake): port the rest of this
    pLineSystem = CVenusVisualManager.GetInstance().m_pResourceSystem
    NTL_ASSERTE(pLineSystem != None)

    if not pLineSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_COLOR, "&Insert Emitter Color")
    if not pLineSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_SIZE, "&Insert Emitter Size")
    if not pLineSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRT2DROTATE):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_2DROTATE, "&Insert Emitter Rotate")

    menu.AppendMenu(MF_SEPARATOR, 0, "")
    if pLineSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR) and not pLineSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTICOLOR):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_MULTI_COLOR, "&Insert Emitter Multi Color")
    if pLineSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE) and not pLineSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTISIZE):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_MULTI_SIZE, "&Insert Emitter Multi Size")
    if not pLineSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTITEXTURES):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_MULTI_TEXTURES, "&Insert Emitter Multi Textures")
    if pLineSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRT2DROTATE) and not pLineSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTIROTATE):
        menu.AppendMenu(MF_STRING, POPUP_INSERT_EMITTER_MULTI_ROTATE, "&Insert Emitter Multi Rotate")

    if not pLineSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGSPHERE):
        menu.AppendMenu(MF_SEPARATOR, 0, "")
        menu.AppendMenu(MF_STRING, POPUP_INSERT_SPHERE_EMITTER, "&Insert Sphere Emitter")
break
case _:
    def NTL_ASSERTE(default): ...
break

if GetSelectedItem() != -1:
    menu.AppendMenu(MF_SEPARATOR, 0, "")
    menu.AppendMenu(MF_STRING, ID_EDIT_CUT, "Cut\tCtrl+X(&T)")
    menu.AppendMenu(MF_STRING, ID_EDIT_COPY, "Copy\tCtrl+C(&C)")
if CVenusPropertyContainer.GetInstance().m_nCopySystemDataFlag != 0:
    menu.AppendMenu(MF_SEPARATOR, 0, "")
    menu.AppendMenu(MF_STRING, ID_EDIT_PASTE, "Paste\tCtrl+V(&P)")

if GetSelectedItem() != -1:
    menu.AppendMenu(MF_SEPARATOR, 0, "")
    menu.AppendMenu(MF_STRING, POPUP_DELETE_ACTION, "&Delete Action")

menu.TrackPopupMenu(TPM_LEFTALIGN, point.x, point.y, self)

def GetSelectResourceData(self) -> "RwUInt32":
    NTL_ASSERTE(CVenusVisualManager.GetInstance().m_pResourceEffect != None)
    NTL_ASSERTE(CVenusVisualManager.GetInstance().m_pResourceSystem != None)

    nDataFlag = 0
    nItem = GetSelectedItem()
    if nItem == -1:
        return nDataFlag

    pSelectItem = GetTreeItem(GetSelectedItem())
    pInfo = GetData(pSelectItem)
    match pInfo.GetImage():
        case IMAGE_INDEX_EMITTER_COLOR:
            nDataFlag = rpPRTSTDEMITTERDATAFLAGPRTCOLOR
            break
        case IMAGE_INDEX_EMITTER_TEXCOORDS:
            nDataFlag = rpPRTSTDEMITTERDATAFLAGPRTTEXCOORDS
            break
        case IMAGE_INDEX_EMITTER_2DROTATE:
            nDataFlag = rpPRTSTDEMITTERDATAFLAGPRT2DROTATE
            break
        case IMAGE_INDEX_EMITTER_SIZE:
            nDataFlag = rpPRTSTDEMITTERDATAFLAGPRTSIZE
            break
        case IMAGE_INDEX_EMITTER_MATRIX:
            nDataFlag = rpPRTSTDEMITTERDATAFLAGPRTMATRIX
            break
        case IMAGE_INDEX_EMITTER_HURRICANE:
            nDataFlag = rpPRTSTDEMITTERDATAFLAGPRTHURRICANE
            break
        case IMAGE_INDEX_EMITTER_ORBITPOINT:
            nDataFlag = rpPRTSTDEMITTERDATAFLAGPRTORBITPOINT
            break
        case IMAGE_INDEX_EMITTER_FADE_OUT:
            nDataFlag = rpPRTSTDEMITTERDATAFLAGPRTFADEOUT
            break
        case IMAGE_INDEX_EMITTER_TRAIL:
            nDataFlag = rpPRTSTDEMITTERDATAFLAGTRAIL
            break
        case IMAGE_INDEX_EMITTER_FINISH:
            nDataFlag = rpPRTSTDEMITTERDATAFLAGPRTFINISH
            break
        case IMAGE_INDEX_EMITTER_UVANIM:
            nDataFlag = rpPRTSTDEMITTERDATAFLAGUVANIM
            break

        case IMAGE_INDEX_EMITTER_EMITTER:
            nDataFlag = rpPRTADVEMITTERDATAFLAGPRTEMITTER
            break
        case IMAGE_INDEX_EMITTER_MULTI_COLOR:
            nDataFlag = rpPRTADVEMITTERDATAFLAGMULTICOLOR
            break
        case IMAGE_INDEX_EMITTER_MULTI_TEXCOORDS:
            nDataFlag = rpPRTADVEMITTERDATAFLAGMULTITEXCOORDS
            break
        case IMAGE_INDEX_EMITTER_MULTI_SIZE:
            nDataFlag = rpPRTADVEMITTERDATAFLAGMULTISIZE
            break
        case IMAGE_INDEX_EMITTER_MULTI_ROTATE:
            nDataFlag = rpPRTADVEMITTERDATAFLAGMULTIROTATE
            break

        case IMAGE_INDEX_EMITTER_MULTI_TEXTURES:
            nDataFlag = rpPRTADVEMITTERDATAFLAGMULTITEXTURES
            break

        case IMAGE_INDEX_EMITTER_SPLINE_PATH:
            nDataFlag = rpPRTADVEMITTERDATAFLAGSPLINEPATH
            break

        case IMAGE_INDEX_POINT_EMITTER:
            nDataFlag = rpPRTADVEMITTERDATAFLAGPOINTLIST
            break
        case IMAGE_INDEX_CIRCLE_EMITTER:
            nDataFlag = rpPRTADVEMITTERDATAFLAGCIRCLE
            break
        case IMAGE_INDEX_SPHERE_EMITTER:
            nDataFlag = rpPRTADVEMITTERDATAFLAGSPHERE
            break


        case _:
            NTL_ASSERTE(not "default")
            break
    return nDataFlag

def GetImageIndexFromDataFlag(self, nDataFlag) -> "RwInt32":
    match nDataFlag:
        case rpPRTSTDEMITTERDATAFLAGPRTCOLOR:
            return IMAGE_INDEX_EMITTER_COLOR
            break
        case rpPRTSTDEMITTERDATAFLAGPRTTEXCOORDS:
            return IMAGE_INDEX_EMITTER_TEXCOORDS
            break
        case rpPRTSTDEMITTERDATAFLAGPRT2DROTATE:
            return IMAGE_INDEX_EMITTER_2DROTATE
            break
        case rpPRTSTDEMITTERDATAFLAGPRTSIZE:
            return IMAGE_INDEX_EMITTER_SIZE
            break
        case rpPRTSTDEMITTERDATAFLAGPRTMATRIX:
            return IMAGE_INDEX_EMITTER_MATRIX
            break
        case rpPRTSTDEMITTERDATAFLAGPRTHURRICANE:
            return IMAGE_INDEX_EMITTER_HURRICANE
            break
        case rpPRTSTDEMITTERDATAFLAGPRTORBITPOINT:
            return IMAGE_INDEX_EMITTER_ORBITPOINT
            break
        case rpPRTSTDEMITTERDATAFLAGPRTFADEOUT:
            return IMAGE_INDEX_EMITTER_FADE_OUT
            break
        case rpPRTSTDEMITTERDATAFLAGPRTFINISH:
            return IMAGE_INDEX_EMITTER_FINISH
            break
        case rpPRTSTDEMITTERDATAFLAGTRAIL:
            return IMAGE_INDEX_EMITTER_TRAIL
            break
        case rpPRTSTDEMITTERDATAFLAGUVANIM:
            return IMAGE_INDEX_EMITTER_UVANIM
            break

        case rpPRTADVEMITTERDATAFLAGPRTEMITTER:
            return IMAGE_INDEX_EMITTER_EMITTER
            break
        case rpPRTADVEMITTERDATAFLAGMULTICOLOR:
            return IMAGE_INDEX_EMITTER_MULTI_COLOR
            break
        case rpPRTADVEMITTERDATAFLAGMULTITEXCOORDS:
            return IMAGE_INDEX_EMITTER_MULTI_TEXCOORDS
            break
        case rpPRTADVEMITTERDATAFLAGMULTISIZE:
            return IMAGE_INDEX_EMITTER_MULTI_SIZE
            break

        case rpPRTADVEMITTERDATAFLAGMULTITEXTURES:
            return IMAGE_INDEX_EMITTER_MULTI_TEXTURES
            break

        case rpPRTADVEMITTERDATAFLAGSPLINEPATH:
            return IMAGE_INDEX_EMITTER_SPLINE_PATH
            break

        case rpPRTADVEMITTERDATAFLAGPOINTLIST:
            return IMAGE_INDEX_POINT_EMITTER
            break
        case rpPRTADVEMITTERDATAFLAGCIRCLE:
            return IMAGE_INDEX_CIRCLE_EMITTER
            break
        case rpPRTADVEMITTERDATAFLAGSPHERE:
            return IMAGE_INDEX_SPHERE_EMITTER
            break


        case _:
            NTL_ASSERTE(not "default")
            break
    return -1

def ResetResourceSystem(self) -> None:
    SetRedraw(0)
    m_bListUpdate = False


    DeleteAllItems()
    DeleteAll()

    if CVenusVisualManager.GetInstance().m_pResourceSystem == None:
        m_bListUpdate = True
        SetRedraw(1)
        return

    match CVenusVisualManager.GetInstance().m_pResourceSystem.GetSystemType():
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_PARTICLE:
                pass  # TODO(snake): port the rest of this
        SetResourceSystem(CVenusVisualManager.GetInstance().m_pResourceSystem)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_MESH:
                pass  # TODO(snake): port the rest of this
        SetResourceSystem(CVenusVisualManager.GetInstance().m_pResourceSystem)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_BEAM:
                pass  # TODO(snake): port the rest of this
        SetResourceSystem(CVenusVisualManager.GetInstance().m_pResourceSystem)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_HURRICANE:
                pass  # TODO(snake): port the rest of this
        SetResourceSystem(CVenusVisualManager.GetInstance().m_pResourceSystem)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_LIGHTNING:
                pass  # TODO(snake): port the rest of this
        SetResourceSystem(CVenusVisualManager.GetInstance().m_pResourceSystem)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_DECAL:
                pass  # TODO(snake): port the rest of this
        SetResourceSystem(CVenusVisualManager.GetInstance().m_pResourceSystem)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_POST_EFFECT:
                pass  # TODO(snake): port the rest of this
        SetResourceSystem(CVenusVisualManager.GetInstance().m_pResourceSystem)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_LINE:
                pass  # TODO(snake): port the rest of this
        SetResourceSystem(CVenusVisualManager.GetInstance().m_pResourceSystem)
        break
        case _:
            NTL_ASSERTE(not "default")
        break
    m_bListUpdate = True
    SetRedraw(1)

def SetResourceSystem(self, pResourceSystem) -> None:
    # Color
    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_COLOR], IMAGE_INDEX_EMITTER_COLOR, (DWORD_PTR)&pResourceSystem.m_EmitterPrtCol, None)
    # TexCoords
    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTTEXCOORDS):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_TEXCOORDS], IMAGE_INDEX_EMITTER_TEXCOORDS, (DWORD_PTR)&pResourceSystem.m_EmitterPrtTexCoords, None)
    # 2DRotate
    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRT2DROTATE):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_2DROTATE], IMAGE_INDEX_EMITTER_2DROTATE, (DWORD_PTR)&pResourceSystem.m_EmitterPrtRotate, None)
    # Size
    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_SIZE], IMAGE_INDEX_EMITTER_SIZE, (DWORD_PTR)&pResourceSystem.m_EmitterPrtSize, None)
    # Matrix
    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTMATRIX):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_MATRIX], IMAGE_INDEX_EMITTER_MATRIX, (DWORD_PTR)&pResourceSystem.m_EmitterPrtMatrix, None)
    # Matrix
    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTHURRICANE):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_HURRICANE], IMAGE_INDEX_EMITTER_HURRICANE, (DWORD_PTR)&pResourceSystem.m_EmitterPrtHurricane, None)
    # Matrix
    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTORBITPOINT):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_ORBITPOINT], IMAGE_INDEX_EMITTER_ORBITPOINT, (DWORD_PTR)&pResourceSystem.m_EmitterPrtOrbitPoint, None)

    # Emitter Emitter
    if pResourceSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGPRTEMITTER):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_EMITTER], IMAGE_INDEX_EMITTER_EMITTER, (DWORD_PTR)&pResourceSystem.m_PrtEmitterEmitter, None)
    # Multi Color
    if pResourceSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTICOLOR):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_MULTI_COLOR], IMAGE_INDEX_EMITTER_MULTI_COLOR, (DWORD_PTR)&pResourceSystem.m_EmitterPrtMultiCol, None)
    # Multi TexCoords
    if pResourceSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTITEXCOORDS):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_MULTI_TEXCOORDS], IMAGE_INDEX_EMITTER_MULTI_TEXCOORDS, (DWORD_PTR)&pResourceSystem.m_EmitterPrtMultiTexCoords, None)
    # Multi Size
    if pResourceSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTISIZE):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_MULTI_SIZE], IMAGE_INDEX_EMITTER_MULTI_SIZE, (DWORD_PTR)&pResourceSystem.m_EmitterPrtMultiSize, None)
    # Multi Textures
    if pResourceSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTITEXTURES):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_MULTI_TEXTURES], IMAGE_INDEX_EMITTER_MULTI_TEXTURES, (DWORD_PTR)&pResourceSystem.m_EmitterMultiTextures, None)
    # Trail
    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGTRAIL):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_TRAIL], IMAGE_INDEX_EMITTER_TRAIL, (DWORD_PTR)&pResourceSystem.m_EmitterTrail, None)

    match pResourceSystem.m_nPathEmitterDataFlag:
        case rpPRTADVEMITTERDATAFLAGSPLINEPATH:
            InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_SPLINE_PATH], IMAGE_INDEX_EMITTER_SPLINE_PATH, (DWORD_PTR)&pResourceSystem.m_EmitterPrtSplinePath, None)
        break

    match pResourceSystem.m_nPointEmitterDataFlag:
        case rpPRTADVEMITTERDATAFLAGPOINTLIST:
            InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_POINT_EMITTER], IMAGE_INDEX_POINT_EMITTER, (DWORD_PTR)&pResourceSystem.m_EmitterPtList, None)
        break
        case rpPRTADVEMITTERDATAFLAGCIRCLE:
            InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_CIRCLE_EMITTER], IMAGE_INDEX_CIRCLE_EMITTER, (DWORD_PTR)&pResourceSystem.m_EmitterPtrCircle, None)
        break
        case rpPRTADVEMITTERDATAFLAGSPHERE:
            InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_SPHERE_EMITTER], IMAGE_INDEX_SPHERE_EMITTER, (DWORD_PTR)&pResourceSystem.m_EmitterPtrSphere, None)
        break

def SetResourceSystem(self, pResourceSystem) -> None:
    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_COLOR], IMAGE_INDEX_EMITTER_COLOR, (DWORD_PTR)&pResourceSystem.m_EmitterPrtCol, None)
    # 2DRotate
    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRT2DROTATE):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_2DROTATE], IMAGE_INDEX_EMITTER_2DROTATE, (DWORD_PTR)&pResourceSystem.m_EmitterPrtRotate, None)
    # Size
    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_SIZE], IMAGE_INDEX_EMITTER_SIZE, (DWORD_PTR)&pResourceSystem.m_EmitterPrtSize, None)
    if pResourceSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTICOLOR):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_MULTI_COLOR], IMAGE_INDEX_EMITTER_MULTI_COLOR, (DWORD_PTR)&pResourceSystem.m_EmitterPrtMultiCol, None)
    if pResourceSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTISIZE):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_MULTI_SIZE], IMAGE_INDEX_EMITTER_MULTI_SIZE, (DWORD_PTR)&pResourceSystem.m_EmitterPrtMultiSize, None)
    if pResourceSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTIROTATE):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_MULTI_ROTATE], IMAGE_INDEX_EMITTER_MULTI_ROTATE, (DWORD_PTR)&pResourceSystem.m_EmitterPrtMultiRotate, None)
    # Trail
    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGTRAIL):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_TRAIL], IMAGE_INDEX_EMITTER_TRAIL, (DWORD_PTR)&pResourceSystem.m_EmitterTrail, None)

    match pResourceSystem.m_nPathEmitterDataFlag:
        case rpPRTADVEMITTERDATAFLAGSPLINEPATH:
            InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_SPLINE_PATH], IMAGE_INDEX_EMITTER_SPLINE_PATH, (DWORD_PTR)&pResourceSystem.m_EmitterPrtSplinePath, None)
        break

    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTFINISH):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_FINISH], IMAGE_INDEX_EMITTER_FINISH, (DWORD_PTR)&pResourceSystem.m_EmitterPrtFinish, None)

def SetResourceSystem(self, pResourceSystem) -> None:
    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_COLOR], IMAGE_INDEX_EMITTER_COLOR, (DWORD_PTR)&pResourceSystem.m_EmitterPrtCol, None)
    # Size
    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_SIZE], IMAGE_INDEX_EMITTER_SIZE, (DWORD_PTR)&pResourceSystem.m_EmitterPrtSize, None)
    # fade Out
    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTFADEOUT):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_FADE_OUT], IMAGE_INDEX_EMITTER_FADE_OUT, (DWORD_PTR)&pResourceSystem.m_EmitterPrtFadeOut, None)
    if pResourceSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTICOLOR):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_MULTI_COLOR], IMAGE_INDEX_EMITTER_MULTI_COLOR, (DWORD_PTR)&pResourceSystem.m_EmitterPrtMultiCol, None)
    if pResourceSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTISIZE):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_MULTI_SIZE], IMAGE_INDEX_EMITTER_MULTI_SIZE, (DWORD_PTR)&pResourceSystem.m_EmitterPrtMultiSize, None)
    # Multi Textures
    if pResourceSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTITEXTURES):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_MULTI_TEXTURES], IMAGE_INDEX_EMITTER_MULTI_TEXTURES, (DWORD_PTR)&pResourceSystem.m_EmitterMultiTextures, None)

    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTFINISH):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_FINISH], IMAGE_INDEX_EMITTER_FINISH, (DWORD_PTR)&pResourceSystem.m_EmitterPrtFinish, None)

def SetResourceSystem(self, pResourceSystem) -> None:
    SetResourceSystem(pResourceSystem)

def SetResourceSystem(self, pResourceSystem) -> None:
    SetResourceSystem(pResourceSystem)

def SetResourceSystem(self, pResourceSystem) -> None:
    SetResourceSystem(pResourceSystem)

def SetResourceSystem(self, pResourceSystem) -> None:
    SetResourceSystem(pResourceSystem)

    # Rotate
    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRT2DROTATE):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_2DROTATE], IMAGE_INDEX_EMITTER_2DROTATE, (DWORD_PTR)&pResourceSystem.m_EmitterPrtRotate, None)

    # UV Animation
    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGUVANIM):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_UVANIM], IMAGE_INDEX_EMITTER_UVANIM, (DWORD_PTR)&pResourceSystem.m_EmitterUVAnim, None)

def SetResourceSystem(self, pResourceSystem) -> None:
    # Color
    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_COLOR], IMAGE_INDEX_EMITTER_COLOR, (DWORD_PTR)&pResourceSystem.m_EmitterPrtCol, None)

    # Multi Color
    if pResourceSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTICOLOR):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_MULTI_COLOR], IMAGE_INDEX_EMITTER_MULTI_COLOR, (DWORD_PTR)&pResourceSystem.m_EmitterPrtMultiCol, None)

    # Multi Textures
    if pResourceSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTITEXTURES):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_MULTI_TEXTURES], IMAGE_INDEX_EMITTER_MULTI_TEXTURES, (DWORD_PTR)&pResourceSystem.m_EmitterMultiTextures, None)

def SetResourceSystem(self, pResourceSystem) -> None:
    SetResourceSystem(pResourceSystem)

    # Sphere Emitter
    if pResourceSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGSPHERE):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_SPHERE_EMITTER], IMAGE_INDEX_SPHERE_EMITTER, (DWORD_PTR)&pResourceSystem.m_EmitterSphere, None)

    # Rotate
    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRT2DROTATE):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_2DROTATE], IMAGE_INDEX_EMITTER_2DROTATE, (DWORD_PTR)&pResourceSystem.m_EmitterPrtRotate, None)

    # Multi Rotate
    if pResourceSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTIROTATE):
        InsertTreeItem(EFFECT_ACTION_STRING[IMAGE_INDEX_EMITTER_MULTI_ROTATE], IMAGE_INDEX_EMITTER_MULTI_ROTATE, (DWORD_PTR)&pResourceSystem.m_EmitterPrtMultiRotate, None)

#------------------------------------------------------------------
#	FuncName	: CopyAction
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def CopyAction(self, nImage, nEmitterDataFlag, dataPtr) -> None:
    NTL_ASSERTE(CVenusPropertyContainer.GetInstance().m_pCopyResourceEffect != None)
    NTL_ASSERTE(CVenusPropertyContainer.GetInstance().m_pCopyResourceSystem != None)

    NTL_ASSERTE(CVenusVisualManager.GetInstance().m_pResourceEffect != None)
    NTL_ASSERTE(CVenusVisualManager.GetInstance().m_pResourceSystem != None)

    CVenusPropertyContainer.GetInstance().SetEmitterDataFlag(CVenusVisualManager.GetInstance().m_pResourceSystem, nEmitterDataFlag, CVenusPropertyContainer.GetInstance().m_pCopyResourceSystem)
    CVenusVisualManager.GetInstance().ResetInstanceEffect(CVenusVisualManager.GetInstance().m_pResourceEffect.GetName())

    InsertTreeItem(EFFECT_ACTION_STRING[nImage], nImage, dataPtr, None, LVIS_SELECTED | LVIS_FOCUSED)
    InvalidateRect(None, True)

#------------------------------------------------------------------
#	FuncName	: CreateAction
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def CreateAction(self, nImage, nEmitterDataFlag, dataPtr) -> None:
    NTL_ASSERTE(CVenusVisualManager.GetInstance().m_pResourceEffect != None)
    NTL_ASSERTE(CVenusVisualManager.GetInstance().m_pResourceSystem != None)

    CVenusPropertyContainer.GetInstance().SetEmitterDataFlag(CVenusVisualManager.GetInstance().m_pResourceSystem, nEmitterDataFlag)

    CVenusVisualManager.GetInstance().ResetInstanceEffect(CVenusVisualManager.GetInstance().m_pResourceEffect.GetName())

    InsertTreeItem(EFFECT_ACTION_STRING[nImage], nImage, dataPtr, None, LVIS_SELECTED | LVIS_FOCUSED)
    InvalidateRect(None, True)


def OnInsertEmitterColor(self) -> None:
    CreateAction(IMAGE_INDEX_EMITTER_COLOR, rpPRTSTDEMITTERDATAFLAGPRTCOLOR, None)
def OnInsertEmitterTexcoords(self) -> None:
    CreateAction(IMAGE_INDEX_EMITTER_TEXCOORDS, rpPRTSTDEMITTERDATAFLAGPRTTEXCOORDS, None)

def OnInsertEmitter2drotate(self) -> None:
    CreateAction(IMAGE_INDEX_EMITTER_2DROTATE, rpPRTSTDEMITTERDATAFLAGPRT2DROTATE, None)

def OnInsertEmitterSize(self) -> None:
    CreateAction(IMAGE_INDEX_EMITTER_SIZE, rpPRTSTDEMITTERDATAFLAGPRTSIZE, None)
def OnInsertEmitterMatrix(self) -> None:
    CreateAction(IMAGE_INDEX_EMITTER_MATRIX, rpPRTSTDEMITTERDATAFLAGPRTMATRIX, None)

def OnInsertEmitterHurricane(self) -> None:
    CreateAction(IMAGE_INDEX_EMITTER_HURRICANE, rpPRTSTDEMITTERDATAFLAGPRTHURRICANE, None)
def OnInsertEmitterOrbitPoint(self) -> None:
    CreateAction(IMAGE_INDEX_EMITTER_ORBITPOINT, rpPRTSTDEMITTERDATAFLAGPRTORBITPOINT, None)

def OnInsertEmitterFadeOut(self) -> None:
    CreateAction(IMAGE_INDEX_EMITTER_FADE_OUT, rpPRTSTDEMITTERDATAFLAGPRTFADEOUT, None)

def OnInsertEmitterFinish(self) -> None:
    CreateAction(IMAGE_INDEX_EMITTER_FINISH, rpPRTSTDEMITTERDATAFLAGPRTFINISH, None)


def OnInsertAttachSystem(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    if CVenusVisualManager.GetInstance().m_pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTMATRIX):
        #		RwUInt32 result = AfxMessageBox("Matrix Action 과 Sub System 을 같이 쓰면 에러가 난다.\n에러가 나는 이유는 현재 알수가 없으므로 Matrix 속성을 지우고 해라", MB_OK);
        return
    CreateAction(IMAGE_INDEX_EMITTER_EMITTER, rpPRTADVEMITTERDATAFLAGPRTEMITTER, None)

def OnInsertEmitterMultiColor(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    CreateAction(IMAGE_INDEX_EMITTER_MULTI_COLOR, rpPRTADVEMITTERDATAFLAGMULTICOLOR, None)

def OnInsertEmitterMultiSize(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    CreateAction(IMAGE_INDEX_EMITTER_MULTI_SIZE, rpPRTADVEMITTERDATAFLAGMULTISIZE, None)
def OnInsertEmitterMultiRotate(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    CreateAction(IMAGE_INDEX_EMITTER_MULTI_ROTATE, rpPRTADVEMITTERDATAFLAGMULTIROTATE, None)

def OnInsertEmitterMultiTexcoords(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    CreateAction(IMAGE_INDEX_EMITTER_MULTI_TEXCOORDS, rpPRTADVEMITTERDATAFLAGMULTITEXCOORDS, None)

def OnInsertEmitterMultiTextures(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    CreateAction(IMAGE_INDEX_EMITTER_MULTI_TEXTURES, rpPRTADVEMITTERDATAFLAGMULTITEXTURES, None)

def OnInsertPointEmitter(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    CreateAction(IMAGE_INDEX_POINT_EMITTER, rpPRTADVEMITTERDATAFLAGPOINTLIST, None)

def OnInsertCircleEmitter(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    CreateAction(IMAGE_INDEX_CIRCLE_EMITTER, rpPRTADVEMITTERDATAFLAGCIRCLE, None)

def OnInsertSphereEmitter(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    CreateAction(IMAGE_INDEX_SPHERE_EMITTER, rpPRTADVEMITTERDATAFLAGSPHERE, None)


def OnInsertEmitterSplinePath(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    CreateAction(IMAGE_INDEX_EMITTER_SPLINE_PATH, rpPRTADVEMITTERDATAFLAGSPLINEPATH, None)

def OnInsertEmitterTrail(self) -> None:
    CreateAction(IMAGE_INDEX_EMITTER_TRAIL, rpPRTSTDEMITTERDATAFLAGTRAIL, None)

def OnInsertEmitterUvanim(self) -> None:
    CreateAction(IMAGE_INDEX_EMITTER_UVANIM, rpPRTSTDEMITTERDATAFLAGUVANIM, None)

def OnDeleteAction(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    if AfxMessageBox("really ?", MB_OKCANCEL) != IDOK:
        return
    nDataFlag = GetSelectResourceData()
    nMultiDataFlag = 0

    match nDataFlag:
        case rpPRTSTDEMITTERDATAFLAGPRTCOLOR:
            nMultiDataFlag = rpPRTADVEMITTERDATAFLAGMULTICOLOR
            break
        case rpPRTSTDEMITTERDATAFLAGPRTTEXCOORDS:
            nMultiDataFlag = rpPRTADVEMITTERDATAFLAGMULTITEXCOORDS
            break
        case rpPRTSTDEMITTERDATAFLAGPRTSIZE:
            nMultiDataFlag = rpPRTADVEMITTERDATAFLAGMULTISIZE
            break

    if CVenusVisualManager.GetInstance().m_pResourceSystem != None:
        CVenusPropertyContainer.GetInstance().DeleteEmitterDataFlag(CVenusVisualManager.GetInstance().m_pResourceSystem, nDataFlag)

        if nMultiDataFlag != 0 and CVenusVisualManager.GetInstance().m_pResourceSystem.IsEmitterDataFlag(nMultiDataFlag):
            CVenusPropertyContainer.GetInstance().DeleteEmitterDataFlag(CVenusVisualManager.GetInstance().m_pResourceSystem, nMultiDataFlag)
            CVenusVisualManager.GetInstance().m_pResourceEffect.ResetSubSystem()
            CVenusVisualManager.GetInstance().ResetInstanceEffect(CVenusVisualManager.GetInstance().m_pResourceEffect.GetName())
            ResetResourceSystem()
        else:
            CVenusVisualManager.GetInstance().m_pResourceEffect.ResetSubSystem()
            CVenusVisualManager.GetInstance().ResetInstanceEffect(CVenusVisualManager.GetInstance().m_pResourceEffect.GetName())
            DeleteItemEx(GetTreeItem(GetSelectedItem()), GetSelectedItem())
    InvalidateRect(None, True)


def OnLvnItemchanged(self, pNMHDR, pResult) -> None:
    pNMLV = LPNMLISTVIEW(pNMHDR)
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    if m_bListUpdate:
        nDataFlag = GetSelectResourceData()

        CVenusVisualManager.GetInstance().SetSelectResourceData(CVenusVisualManager.GetInstance().m_pResourceEffect, CVenusVisualManager.GetInstance().m_pResourceSystem, nDataFlag)

        pView = gGetEditLayer(EDIT_LAYER_EFFECT_EDIT)
        pView.ResetPropertiesOnly()

    *pResult = 0

def OnNMClick(self, pNMHDR, pResult) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    nDataFlag = GetSelectResourceData()

    CVenusVisualManager.GetInstance().SetSelectResourceData(CVenusVisualManager.GetInstance().m_pResourceEffect, CVenusVisualManager.GetInstance().m_pResourceSystem, nDataFlag)

    pView = gGetEditLayer(EDIT_LAYER_EFFECT_EDIT)
    pView.ResetPropertiesOnly()

    *pResult = 0

def OnEditCopy(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    nDataFlag = GetSelectResourceData()
    CVenusPropertyContainer.GetInstance().SetCopyResourceData(True, CVenusVisualManager.GetInstance().m_pResourceEffect, CVenusVisualManager.GetInstance().m_pResourceSystem, nDataFlag)

def OnEditCut(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    nDataFlag = GetSelectResourceData()
    CVenusPropertyContainer.GetInstance().SetCopyResourceData(False, CVenusVisualManager.GetInstance().m_pResourceEffect, CVenusVisualManager.GetInstance().m_pResourceSystem, nDataFlag)

def OnEditPaste(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    NTL_ASSERTE(CVenusPropertyContainer.GetInstance().m_pCopyResourceEffect != None)
    NTL_ASSERTE(CVenusPropertyContainer.GetInstance().m_pCopyResourceSystem != None)
    NTL_ASSERTE(CVenusPropertyContainer.GetInstance().m_nCopySystemDataFlag != 0)

    NTL_ASSERTE(CVenusVisualManager.GetInstance().m_pResourceEffect != None)
    NTL_ASSERTE(CVenusVisualManager.GetInstance().m_pResourceSystem != None)

    # 같은 flag 가 세팅되어 있는지 확인해서 세팅되어 있지 않을때만 copy 한다
    if CVenusVisualManager.GetInstance().m_pResourceSystem.IsEmitterDataFlag(CVenusPropertyContainer.GetInstance().m_nCopySystemDataFlag):
        AfxMessageBox(CStringManager.GetInstance().GetString(STRING_ALREADY_SETTING_FLAG), MB_OK)
        return
    # 같은 system type 일 경우만 복사한다
    if CVenusPropertyContainer.GetInstance().m_pCopyResourceSystem.GetSystemType() != CVenusVisualManager.GetInstance().m_pResourceSystem.GetSystemType():
        AfxMessageBox(CStringManager.GetInstance().GetString(STRING_DIFFERENT_SYSTEM_TYPE), MB_OK)
        return

    CopyAction(GetImageIndexFromDataFlag(CVenusPropertyContainer.GetInstance().m_nCopySystemDataFlag), CVenusPropertyContainer.GetInstance().m_nCopySystemDataFlag, None)

    if not CVenusPropertyContainer.GetInstance().m_bCopyResourceData:
        CVenusPropertyContainer.GetInstance().DeleteEmitterDataFlag(CVenusPropertyContainer.GetInstance().m_pCopyResourceSystem, CVenusPropertyContainer.GetInstance().m_nCopySystemDataFlag)
        CVenusPropertyContainer.GetInstance().m_pCopyResourceEffect.ResetSubSystem()

        CVenusVisualManager.GetInstance().ResetInstanceEffect(CVenusPropertyContainer.GetInstance().m_pCopyResourceEffect.GetName())

        ResetResourceSystem()

        CVenusPropertyContainer.GetInstance().SetCopyResourceData(True, None, None, 0)

def OnKeyDown(self, nChar, nRepCnt, nFlags) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    match nChar:
        case VK_CONTROL:
            pass  # TODO(snake): port the rest of this
        break
        case 'C':
            if nFlags & MK_CONTROL:
                OnEditCopy()
        break
        case 'T':
            if nFlags & MK_CONTROL:
                OnEditCut()
        break
        case 'V':
            if nFlags & MK_CONTROL:
                if CVenusVisualManager.GetInstance().m_pResourceEffect != None and CVenusVisualManager.GetInstance().m_pResourceSystem != None and CVenusPropertyContainer.GetInstance().m_nCopySystemDataFlag != 0:
                    OnEditPaste()
        break
        case VK_DELETE:
            if GetSelectedItem() != -1:
                OnDeleteAction()
        break

    CVenusGridCtrl.OnKeyDown(nChar, nRepCnt, nFlags)

def OnKeyUp(self, nChar, nRepCnt, nFlags) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    match nChar:
        case VK_CONTROL:
            pass  # TODO(snake): port the rest of this
        break

    CVenusGridCtrl.OnKeyUp(nChar, nRepCnt, nFlags)
