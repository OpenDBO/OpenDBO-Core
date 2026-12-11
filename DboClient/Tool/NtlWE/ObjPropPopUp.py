# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/ObjPropPopUp.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/ObjPropPopUp.cpp` (588 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ObjPropPopUp.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)

from NtlWE import *  # noqa: F403 (it is fine)
from NtlWEDoc import *  # noqa: F403 (it is fine)

from rtltmap import *  # noqa: F403 (it is fine)

from ntltext import *  # noqa: F403 (it is fine)

from NtlSLAPI import *  # noqa: F403 (it is fine)

from TableContainer import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from Table import *  # noqa: F403 (it is fine)

from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager4RwWorld import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)

from ObjPropPopUp import *  # noqa: F403 (it is fine)

# CObjPropPopUp 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CObjPropPopUp::IDD, pParent)
        def m_strGUID(_T) -> ",":
            def m_strAABB(_T) -> ",":
                def m_strMax(_T) -> ",":
                    def m_CurName(null) -> ",":
                        def m_NameIndexInput(_T) -> ",":
                            def m_strVisibilityDist(_T) -> ",":
                                def m_DoodadName(_T) -> ",":
                                    def m_MilePostGUID(_T) -> ",":
                                        def m_MilePostMemo(null) -> ",":
                                            pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_SID, m_strGUID)
    DDX_Text(pDX, IDC_AABB, m_strAABB)
    #DDX_Text(pDX, IDC_VISIBILITY_DIST, m_strVisibilityDist);
    DDX_Control(pDX, IDC_TRIGGER, m_EnableTrigger)
    DDX_Text(pDX, IDC_AABB_MAX, m_strMax)
    DDX_Control(pDX, IDC_BITPROP, m_cbBitProp)
    DDX_Control(pDX, IDC_LTMAP_FLAGS_OBJECT, m_cbLtMapFlagsObject)
    DDX_Control(pDX, IDC_LTMAP_FLAGS_MATERIAL, m_cbLtMapFlagsMaterial)
    DDX_Text(pDX, IDC_NAME_INDEX_CUR, m_CurName)
    DDX_Text(pDX, IDC_NAME_INDEX_INPUT, m_NameIndexInput)
    DDX_Text(pDX, IDC_VISIBLE_DISTANCE, m_strVisibilityDist)
    DDX_Text(pDX, IDC_OBJ_NAME, m_DoodadName)
    DDX_Text(pDX, IDC_OBJ_ID, m_DoodadID)
    DDX_Text(pDX, IDC_MILEPOST_GUID, m_MilePostGUID)
    DDX_Text(pDX, IDC_MILEPOST_MEMO, m_MilePostMemo)
    DDX_Control(pDX, IDC_MILEPOST_GUID, m_MilePostEditCtrl)
    DDX_Control(pDX, IDC_OBJECT_TYPE, m_cbObjectType)
    DDX_Control(pDX, IDC_MINIMAP_LAYER, m_cbMinimapLayer)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_DESTROY():
        def ON_BN_CLICKED(arg0, OnBnClickedTrigger):
            def ON_EN_CHANGE(arg0, OnEnChangeVisibilityDist):
                def ON_BN_CLICKED(arg0, OnBnClickedOk):
                    def END_MESSAGE_MAP():


                        # CObjPropPopUp 메시지 처리기입니다.

                        def OnInitDialog(self) -> "BOOL":
                            CDialog.OnInitDialog()

                            # add string
                            m_cbMinimapLayer.ResetContent()
                            m_cbMinimapLayer.AddString("LAYER_ONE")
                            m_cbMinimapLayer.AddString("LAYER_TWO")

                            m_cbBitProp.ResetContent()
                            m_cbBitProp.AddString("Alterable")
                            m_cbBitProp.AddString("Selection")
                            m_cbBitProp.AddString("Portal")
                            m_cbBitProp.AddString("P.E. Collision")
                            m_cbBitProp.AddString("Shadow Prop")

                            m_cbLtMapFlagsObject.ResetContent()
                            m_cbLtMapFlagsObject.AddString("rtLTMAPOBJECTLIGHTMAP")
                            m_cbLtMapFlagsObject.AddString("rtLTMAPOBJECTVERTEXLIGHT")
                            m_cbLtMapFlagsObject.AddString("rtLTMAPOBJECTNOSHADOW")
                            m_cbLtMapFlagsObject.EnableWindow(GetSceneManager().GetActiveWorldType() == AW_RWWORLD)

                            m_cbLtMapFlagsMaterial.ResetContent()
                            m_cbLtMapFlagsMaterial.AddString("rtLTMAPMATERIALLIGHTMAP")
                            m_cbLtMapFlagsMaterial.AddString("rtLTMAPMATERIALAREALIGHT")
                            m_cbLtMapFlagsMaterial.AddString("rtLTMAPMATERIALNOSHADOW")
                            m_cbLtMapFlagsMaterial.AddString("rtLTMAPMATERIALSKY")
                            m_cbLtMapFlagsMaterial.AddString("rtLTMAPMATERIALFLATSHADE")
                            m_cbLtMapFlagsMaterial.AddString("rtLTMAPMATERIALVERTEXLIGHT")
                            m_cbLtMapFlagsMaterial.EnableWindow(GetSceneManager().GetActiveWorldType() == AW_RWWORLD)

                            #
                            # CRect WindowSize;
                            # dGETFRM()->GetWindowRect(&WindowSize);
                            #
                            # // position the dialog
                            # POINT ScreenPos;
                            # //ScreenPos.x = (RwInt32)dGET_MOUSE()->GetPosClicked().x;
                            # //ScreenPos.y = (RwInt32)dGET_MOUSE()->GetPosClicked().y;
                            # ScreenPos.x = (RwInt32)WindowSize.Width() / 2;
                            # ScreenPos.y = (RwInt32)WindowSize.Height() / 2;;
                            # ClientToScreen(&ScreenPos);
                            #
                            # CRect myRect;
                            # GetClientRect(&myRect);
                            # ClientToScreen(myRect);
                            # MoveWindow(ScreenPos.x, ScreenPos.y, myRect.Width() + 10, myRect.Height() + 20);
                            # display doodads property
                            pNtlPLObject = dGETHDL().GetCurDoodad()
                            if pNtlPLObject == None:
                                return False

                            # doodads name
                            m_DoodadName.Format("%s", pNtlPLObject.GetName())
                            m_DoodadID.Format("%u", pNtlPLObject.GetObjectSerialID())

                            if pNtlPLObject.GetProperty().GetObjectType() == E_OBJECT_MILEPOST:
                                m_MilePostEditCtrl.EnableWindow(True)
                                m_MilePostGUID.Format("%d", pNtlPLObject.GetMilepostID())

                                pTextMobTbl = CTextTable(API_GetTableContainer().GetTextAllTable().GetMilePostTable())
                                TableIdx = TBLIDX(pNtlPLObject.GetMilepostID())

                                WStr: "str" = None
                                if pTextMobTbl.GetText(TableIdx, WStr):
                                    MBStr = [None] * 256  # was RwChar[256]
                                    .WideCharToMultiByte(GetACP(), 0, WStr.c_str(), -1, MBStr, 256, None, None)
                                    m_MilePostMemo = MBStr
                                else:
                                    m_MilePostMemo = "null"
                            else:
                                m_MilePostEditCtrl.EnableWindow(False)
                                m_MilePostGUID = "0"
                                m_MilePostMemo = "null"

                            # display doodads property; serial
                            if pNtlPLObject.GetSID() == 0xffffffff:
                                m_strGUID.Format("null")
                            else:
                                m_strGUID.Format("%d", pNtlPLObject.GetSID())


                            # display object name index
                            if pNtlPLObject.GetObjNameIdx() == 0xffffffff or pNtlPLObject.GetObjNameIdx() == 999:
                                m_CurName.Format("null")
                            else:
                                pTextMobTbl = CTextTable(API_GetTableContainer().GetTextAllTable().GetObjectTbl())
                                TableIdx = TBLIDX(pNtlPLObject.GetObjNameIdx())

                                WStr: "str" = None
                                if pTextMobTbl.GetText(TableIdx, WStr):
                                    m_NtlDoodadsPropParam.NameIdx = DWORD(TableIdx)

                                    MBStr = [None] * 256  # was RwChar[256]
                                    .WideCharToMultiByte(GetACP(), 0, WStr.c_str(), -1, MBStr, 256, None, None)
                                    m_CurName = MBStr
                                else:
                                    m_CurName.Format("null")

                            # display doodads property; AABB
                            AABB = pNtlPLObject.GetTriggerAABBInfo()
                            m_strAABB.Format("(%.2f, %.2f, %.2f)", AABB.inf.x, AABB.inf.y, AABB.inf.z)
                            m_strMax.Format("(%.2f, %.2f, %.2f)", AABB.sup.x, AABB.sup.y, AABB.sup.z)

                            m_strVisibilityDist.Format("%.2f", pNtlPLObject.GetVisibleCullingDistance())

                            m_EnableTrigger.SetCheck(pNtlPLObject.GetFlags() & NTL_PLEFLAG_TRIGGER)

                            m_cbObjectType.SetCurSel(pNtlPLObject.GetObjectType())

                            m_cbMinimapLayer.SetCheck(0, pNtlPLObject.GetMinimapLayer() & NTL_PLEFLAG_MINIMAP_LAYER_ONE)
                            m_cbMinimapLayer.SetCheck(1, pNtlPLObject.GetMinimapLayer() & NTL_PLEFLAG_MINIMAP_LAYER_TWO)

                            m_cbBitProp.SetCheck(0, pNtlPLObject.GetFlags() & NTL_PLEFLAG_ALTERABLE)
                            m_cbBitProp.SetCheck(1, pNtlPLObject.GetFlags() & NTL_PLEFLAG_SELECTION)
                            m_cbBitProp.SetCheck(2, pNtlPLObject.GetFlags() & NTL_PLEFLAG_PORTAL)
                            m_cbBitProp.SetCheck(3, pNtlPLObject.GetFlags() & NTL_PLEFLAG_PECOLLISION)
                            m_cbBitProp.SetCheck(4, pNtlPLObject.GetFlags() & NTL_PLEFLAG_SHADOW_PROP)

                            m_cbLtMapFlagsObject.SetCheck(0, pNtlPLObject.GetLightMapObjectFlags() & rtLTMAPOBJECTLIGHTMAP)
                            m_cbLtMapFlagsObject.SetCheck(1, pNtlPLObject.GetLightMapObjectFlags() & rtLTMAPOBJECTVERTEXLIGHT)
                            m_cbLtMapFlagsObject.SetCheck(2, pNtlPLObject.GetLightMapObjectFlags() & rtLTMAPOBJECTNOSHADOW)

                            m_cbLtMapFlagsMaterial.SetCheck(0, pNtlPLObject.GetLightMapMaterialFlags() & rtLTMAPMATERIALLIGHTMAP)
                            m_cbLtMapFlagsMaterial.SetCheck(1, pNtlPLObject.GetLightMapMaterialFlags() & rtLTMAPMATERIALAREALIGHT)
                            m_cbLtMapFlagsMaterial.SetCheck(2, pNtlPLObject.GetLightMapMaterialFlags() & rtLTMAPMATERIALNOSHADOW)
                            m_cbLtMapFlagsMaterial.SetCheck(3, pNtlPLObject.GetLightMapMaterialFlags() & rtLTMAPMATERIALSKY)
                            m_cbLtMapFlagsMaterial.SetCheck(4, pNtlPLObject.GetLightMapMaterialFlags() & rtLTMAPMATERIALFLATSHADE)
                            m_cbLtMapFlagsMaterial.SetCheck(5, pNtlPLObject.GetLightMapMaterialFlags() & rtLTMAPMATERIALVERTEXLIGHT)

                            sNtlDoodadsPropParam = dGETHDL().GetCurDoodadsPropParam()
                            CopyMemory(m_NtlDoodadsPropParam, sNtlDoodadsPropParam, len(sNTL_DOODADS_PROP_PARAM))
                            #
                            # 	// doodads name
                            # 	m_DoodadName	= sNtlDoodadsPropParam._Name;
                            #
                            # 	// Milepost
                            # 	if(sNtlDoodadsPropParam._MilePostEnable)
                            # 	{
                            # 		m_MilePostEditCtrl.EnableWindow(TRUE);
                            #
                            # 		m_MilePostGUID.Format("%d", sNtlDoodadsPropParam._MilePostID);
                            #
                            # 		CTextTable*	pTextMobTbl	= static_cast<CTextTable*>(API_GetTableContainer()->GetTextAllTable()->GetMilePostTable());
                            # 		TBLIDX		TableIdx	= static_cast<TBLIDX>(sNtlDoodadsPropParam._MilePostID);
                            #
                            # 		std::wstring WStr;
                            # 		if(pTextMobTbl->GetText(TableIdx, &WStr))
                            # 		{
                            # 			RwChar MBStr[256];
                            # 			::WideCharToMultiByte(GetACP(), 0, WStr.c_str(), -1, MBStr, 256, NULL, NULL);
                            # 			m_MilePostMemo = MBStr;
                            # 		}
                            # 		else
                            # 		{
                            # 			m_MilePostMemo = "null";
                            # 		}
                            # 	}
                            # 	else
                            # 	{
                            # 		m_MilePostEditCtrl.EnableWindow(FALSE);
                            #
                            # 		m_MilePostGUID = "0";
                            # 		m_MilePostMemo = "null";
                            # 	}
                            #
                            # 	// display doodads property; serial
                            # 	if(sNtlDoodadsPropParam.SerialID == 0xffffffff)
                            # 	{
                            # 		m_strGUID.Format("null");
                            # 	}
                            # 	else
                            # 	{
                            # 		m_strGUID.Format("%d", sNtlDoodadsPropParam.SerialID);
                            # 	}
                            #
                            # 	// display object name index
                            # 	if(sNtlDoodadsPropParam.NameIdx == 0xffffffff || sNtlDoodadsPropParam.NameIdx == 999)
                            # 	{
                            # 		m_CurName.Format("null");
                            # 	}
                            # 	else
                            # 	{
                            # 		CTextTable*	pTextMobTbl	= static_cast<CTextTable*>(API_GetTableContainer()->GetTextAllTable()->GetObjectTbl());
                            # 		TBLIDX		TableIdx	= static_cast<TBLIDX>(sNtlDoodadsPropParam.NameIdx);
                            #
                            # 		std::wstring WStr;
                            # 		if(pTextMobTbl->GetText(TableIdx, &WStr))
                            # 		{
                            # 			m_NtlDoodadsPropParam.NameIdx = static_cast<DWORD>(TableIdx);
                            #
                            # 			RwChar MBStr[256];
                            # 			::WideCharToMultiByte(GetACP(), 0, WStr.c_str(), -1, MBStr, 256, NULL, NULL);
                            # 			m_CurName = MBStr;
                            # 		}
                            # 		else
                            # 		{
                            # 			m_CurName.Format("null");
                            # 		}
                            # 	}
                            #
                            # 	// display doodads property; AABB
                            # 	m_strAABB.Format("(%.2f, %.2f, %.2f)",	sNtlDoodadsPropParam.AABB[0].x,
                            # 											sNtlDoodadsPropParam.AABB[0].y,
                            # 											sNtlDoodadsPropParam.AABB[0].z);
                            # 	m_strMax.Format("(%.2f, %.2f, %.2f)",	sNtlDoodadsPropParam.AABB[1].x,
                            # 											sNtlDoodadsPropParam.AABB[1].y,
                            # 											sNtlDoodadsPropParam.AABB[1].z);
                            #
                            # 	m_strVisibilityDist.Format("%.2f", sNtlDoodadsPropParam.VisibilityDist);
                            #
                            # 	if(sNtlDoodadsPropParam.EnableTrigger)
                            # 	{
                            # 		m_EnableTrigger.SetCheck(TRUE);
                            # 	}
                            # 	else
                            # 	{
                            # 		m_EnableTrigger.SetCheck(FALSE);
                            # 	}
                            #
                            # 	if(sNtlDoodadsPropParam.EnableSelection)
                            # 	{
                            # 		m_cbBitProp.SetCheck(1, TRUE);
                            # 	}
                            # 	else
                            # 	{
                            # 		m_cbBitProp.SetCheck(1, FALSE);
                            # 	}
                            #
                            # 	if(sNtlDoodadsPropParam.EnableAlterable)
                            # 	{
                            # 		m_cbBitProp.SetCheck(0, TRUE);
                            # 	}
                            # 	else
                            # 	{
                            # 		m_cbBitProp.SetCheck(0, FALSE);
                            # 	}
                            #
                            # 	if(sNtlDoodadsPropParam.EnablePortal)
                            # 	{
                            # 		m_cbBitProp.SetCheck(2, TRUE);
                            # 	}
                            # 	else
                            # 	{
                            # 		m_cbBitProp.SetCheck(2, FALSE);
                            # 	}
                            #
                            # 	if(sNtlDoodadsPropParam.EnablePECollision)
                            # 	{
                            # 		m_cbBitProp.SetCheck(3, TRUE);
                            # 	}
                            # 	else
                            # 	{
                            # 		m_cbBitProp.SetCheck(3, FALSE);
                            # 	}
                            #
                            # 	if(sNtlDoodadsPropParam.EnableShadowProp)
                            # 	{
                            # 		m_cbBitProp.SetCheck(4, TRUE);
                            # 	}
                            # 	else
                            # 	{
                            # 		m_cbBitProp.SetCheck(4, FALSE);
                            # 	}

                            UpdateData(False)
                            UpdateData(True)

                            return True  # return TRUE unless you set the focus to a control
                            # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def PreTranslateMessage(self, pMsg) -> "BOOL":
    if pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN:
        UpdateData(True)

        if pMsg.hwnd == GetDlgItem(IDC_NAME_INDEX_INPUT).m_hWnd:
            pTextMobTbl = CTextTable(API_GetTableContainer().GetTextAllTable().GetObjectTbl())
            TableIdx = TBLIDX(atoi(m_NameIndexInput.GetBuffer(0)))

            WStr: "str" = None
            if pTextMobTbl.GetText(TableIdx, WStr):
                m_NtlDoodadsPropParam.NameIdx = DWORD(TableIdx)

                MBStr = [None] * 256  # was RwChar[256]
                .WideCharToMultiByte(GetACP(), 0, WStr.c_str(), -1, MBStr, 256, None, None)
                m_CurName = MBStr
            else:
                AfxMessageBox("Error codes, please try again")
        elif pMsg.hwnd == GetDlgItem(IDC_MILEPOST_GUID).m_hWnd:
            pTextMobTbl = CTextTable(API_GetTableContainer().GetTextAllTable().GetMilePostTable())
            TableIdx = TBLIDX(atoi(m_MilePostGUID.GetBuffer(0)))

            WStr: "str" = None
            if pTextMobTbl.GetText(TableIdx, WStr):
                m_NtlDoodadsPropParam._MilePostID = RwUInt32(TableIdx)

                MBStr = [None] * 256  # was RwChar[256]
                .WideCharToMultiByte(GetACP(), 0, WStr.c_str(), -1, MBStr, 256, None, None)
                m_MilePostMemo = MBStr
            else:
                AfxMessageBox("Error codes, please try again")

        if pMsg.hwnd == GetDlgItem(IDC_VISIBLE_DISTANCE).m_hWnd and pMsg.wParam == VK_RETURN:
            m_NtlDoodadsPropParam.VisibilityDist = RwReal(atof(m_strVisibilityDist.GetBuffer(0)))
            OnBnClickedOk()

        UpdateData(False)

    # prevent keys; escape, return
    if pMsg.message == WM_KEYDOWN:
        match pMsg.wParam:
            case VK_ESCAPE:
                return True
                break
            case VK_RETURN:
                return True
                break
            case _:
                break

    return CDialog.PreTranslateMessage(pMsg)

def OnDestroy(self) -> None:
    pNtlWEDoc = CNtlWEDoc(((AfxGetApp())).m_pDoc)

    m_NtlDoodadsPropParam.EnableSelection = m_cbBitProp.GetCheck(0)
    m_NtlDoodadsPropParam.EnableAlterable = m_cbBitProp.GetCheck(1)
    m_NtlDoodadsPropParam.EnablePortal = m_cbBitProp.GetCheck(2)
    m_NtlDoodadsPropParam.EnablePECollision = m_cbBitProp.GetCheck(3)
    m_NtlDoodadsPropParam.EnableShadowProp = m_cbBitProp.GetCheck(4)

    CopyMemory(pNtlWEDoc.m_NtlDoodadsPropParam, m_NtlDoodadsPropParam, len(sNTL_DOODADS_PROP_PARAM))

    CDialog.OnDestroy()

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.

def OnBnClickedTrigger(self) -> None:
    m_NtlDoodadsPropParam.EnableTrigger = RwInt32(m_EnableTrigger.GetCheck())

    if m_EnableTrigger.GetCheck():
        m_strGUID.Format("%d", dGET_WORLD_PARAM().WorldTriggerSerialID)
        m_NtlDoodadsPropParam.SerialID = dGET_WORLD_PARAM().WorldTriggerSerialID
        UpdateData(False)
    else:
        m_strGUID.Format("null", dGET_WORLD_PARAM().WorldTriggerSerialID)
        m_NtlDoodadsPropParam.SerialID = 0xffffffff
        UpdateData(False)

def OnEnChangeVisibilityDist(self) -> None:
    # TODO:  RICHEDIT 컨트롤인 경우, 이 컨트롤은
    # CDialog::OnInitDialog() 함수를 재지정하고  마스크에 OR 연산하여 설정된
    # ENM_CHANGE 플래그를 지정하여 CRichEditCtrl().SetEventMask()를 호출해야만
    # 해당 알림 메시지를 보냅니다.

    # TODO:  여기에 컨트롤 알림 처리기 코드를 추가합니다.
    UpdateData(True)
    m_NtlDoodadsPropParam.VisibilityDist = RwReal(atof(m_strVisibilityDist.GetBuffer(0)))

def OnBnClickedOk(self) -> None:
    UpdateData(True)

    pNtlPLObject = dGETHDL().GetCurDoodad()

    # LightMap Flags 는 OBJECT_CREATE_PARAM 안에 없으므로 여기서 직접 셋팅 한다.
    # 나중에 다른 부분도 이쪽으로 모두 로직을 옮긴다.

    sNtlFieldProp: "sNTL_FIELD_PROP" = None
    dGETMGR().GetAFieldProp(pNtlPLObject.GetPosition(), sNtlFieldProp)
    if pNtlPLObject.GetObjectType() == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or pNtlPLObject.GetObjectType() == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
        (pNtlPLObject.GetObjectTypePtr()).GetObjectProperty(sNtlFieldProp)

    pNtlPLObject.SetObjectType((m_cbObjectType.GetCurSel() == -1 ? 0 : m_cbObjectType.GetCurSel()))

    if pNtlPLObject.GetObjectType() == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or pNtlPLObject.GetObjectType() == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
        (pNtlPLObject.GetObjectTypePtr()).SetObjectProperty(sNtlFieldProp)

    uiMinimapLayer = 0x00000000
    if m_cbMinimapLayer.GetCheck(0):
        uiMinimapLayer |= NTL_PLEFLAG_MINIMAP_LAYER_ONE
    if m_cbMinimapLayer.GetCheck(1):
        uiMinimapLayer |= NTL_PLEFLAG_MINIMAP_LAYER_TWO
    pNtlPLObject.SetMinimapLayer(uiMinimapLayer)

    if GetSceneManager().GetActiveWorldType() == AW_RWWORLD:
        uiFlags: "RwUInt32" = None

        uiFlags = 0x00000000
        if m_cbLtMapFlagsObject.GetCheck(0):
            uiFlags |= rtLTMAPOBJECTLIGHTMAP
        if m_cbLtMapFlagsObject.GetCheck(1):
            uiFlags |= rtLTMAPOBJECTVERTEXLIGHT
        if m_cbLtMapFlagsObject.GetCheck(2):
            uiFlags |= rtLTMAPOBJECTNOSHADOW
        pNtlPLObject.SetLightMapObjectFlags(uiFlags)

        uiFlags = 0x00000000
        if m_cbLtMapFlagsMaterial.GetCheck(0):
            uiFlags |= rtLTMAPMATERIALLIGHTMAP
        if m_cbLtMapFlagsMaterial.GetCheck(1):
            uiFlags |= rtLTMAPMATERIALAREALIGHT
        if m_cbLtMapFlagsMaterial.GetCheck(2):
            uiFlags |= rtLTMAPMATERIALNOSHADOW
        if m_cbLtMapFlagsMaterial.GetCheck(3):
            uiFlags |= rtLTMAPMATERIALSKY
        if m_cbLtMapFlagsMaterial.GetCheck(4):
            uiFlags |= rtLTMAPMATERIALFLATSHADE
        if m_cbLtMapFlagsMaterial.GetCheck(5):
            uiFlags |= rtLTMAPMATERIALVERTEXLIGHT
        pNtlPLObject.SetLightMapMaterialFlags(uiFlags)

    OnOK()
