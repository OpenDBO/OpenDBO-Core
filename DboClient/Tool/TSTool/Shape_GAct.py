# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Shape_GAct.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Shape_GAct.cpp` (400 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from Shape_GAct import *  # noqa: F403 (it is fine)
from resource import *  # noqa: F403 (it is fine)
from TSDoc import *  # noqa: F403 (it is fine)
from Attr_CONT_GAct import *  # noqa: F403 (it is fine)
from EntityRegisterDiag import *  # noqa: F403 (it is fine)
from AttrEntityMng import *  # noqa: F403 (it is fine)
from OptionListBox import *  # noqa: F403 (it is fine)


def IMPLEMENT_SERIAL(arg0, arg1):


    def __init__(self, point):
        super().__init__()  # was a C++ initializer list: CShape_GEntityCont( point, _T("CT_GAct") )

def __del__(self):
    pass  # TODO(snake): port the rest of this

def ShowContAttrEditBox(self) -> None:
    AttrPage: "CAttr_CONT_GAct" = None
    AttrPage.AddAttr( _T("cid"), m_strContId )

    clListBox: "COptionListBox" = None
    clDiag: "CEntityRegisterDiag" = None
    clDiag.SetListControl( clListBox )

    clDiag.AddAttrPage( AttrPage )

    if IDOK == clDiag.DoModal() and clDiag.GetEditedAttrPage():
        strValue: "CString" = None

        strValue = AttrPage.GetAttr( _T("cid") )
        if strValue.GetLength() != 0:
            m_strContId = strValue

        UpdateHeightInfo()
        GetDoc().OnShapeChange( self )

def ShowEntityAttrAddBox(self) -> None:
    pAttMng = GetAttrEntityMng()

    dwProjMode = GetDoc().GetProjectMode()
    eGroupType = GetDoc().GetSelGroupType()

    dict mapPageList
    dict.iterator itPageList

    dict mapSortedPageList
    dict.iterator itSortedPageList

    if TS_TYPE_QUEST_CS == dwProjMode:
        if eSEL_GROUP_TYPE_MAIN == eGroupType:
            #			mapPageList[pAttMng->GetPage( _T("A_Cine") )] = _T("A_Cine");
            mapPageList[pAttMng.GetPage( _T("A_Dir") )] = _T("A_Dir")
            mapPageList[pAttMng.GetPage( _T("A_ETimerS") )] = _T("A_ETimerS")
            mapPageList[pAttMng.GetPage( _T("A_ETimerE") )] = _T("A_ETimerE")
            #			mapPageList[pAttMng->GetPage( _T("A_InSSM") )] = _T("A_InSSM");
            mapPageList[pAttMng.GetPage( _T("A_Item") )] = _T("A_Item")
            mapPageList[pAttMng.GetPage( _T("A_NPCConv") )] = _T("A_NPCConv")
            #			mapPageList[pAttMng->GetPage( _T("A_OPCam") )] = _T("A_OPCam");
            mapPageList[pAttMng.GetPage( _T("A_QItem") )] = _T("A_QItem")
            mapPageList[pAttMng.GetPage( _T("A_RegQInfo") )] = _T("A_RegQInfo")
            mapPageList[pAttMng.GetPage( _T("A_SToCEvt") )] = _T("A_SToCEvt")
            mapPageList[pAttMng.GetPage( _T("A_TWaitTS") )] = _T("A_TWaitTS")
            mapPageList[pAttMng.GetPage( _T("A_TSState") )] = _T("A_TSState")
            mapPageList[pAttMng.GetPage( _T("A_Potal") )] = _T("A_Potal")
            mapPageList[pAttMng.GetPage( _T("A_ObjState") )] = _T("A_ObjState")
            #			mapPageList[pAttMng->GetPage( _T("A_ConcCheck") )] = _T("A_ConcCheck");
            mapPageList[pAttMng.GetPage( _T("A_ObjConv") )] = _T("A_ObjConv")
            mapPageList[pAttMng.GetPage( _T("A_Hint") )] = _T("A_Hint")
            mapPageList[pAttMng.GetPage( _T("A_SendSvrEvt") )] = _T("A_SendSvrEvt")
            mapPageList[pAttMng.GetPage( _T("A_TMQStage") )] = _T("A_TMQStage")
            mapPageList[pAttMng.GetPage( _T("A_OpenWindow") )] = _T("A_OpenWindow")
            mapPageList[pAttMng.GetPage( _T("A_TMQTimeBonus") )] = _T("A_TMQTimeBonus")
            mapPageList[pAttMng.GetPage( _T("A_BroadCast") )] = _T("A_BroadCast")
            mapPageList[pAttMng.GetPage( _T("A_DirIndicator") )] = _T("A_DirIndicator")
            #			mapPageList[pAttMng->GetPage( _T("A_OperateObject") )] = _T("A_OperateObject");
            mapPageList[pAttMng.GetPage( _T("A_Drop") )] = _T("A_Drop")
            #			mapPageList[pAttMng->GetPage( _T("A_RmvCoupon") )] = _T("A_RmvCoupon");
            mapPageList[pAttMng.GetPage( _T("A_Escort") )] = _T("A_Escort")
            mapPageList[pAttMng.GetPage( _T("A_TMQInfoShow") )] = _T("A_TMQInfoShow")
            mapPageList[pAttMng.GetPage( _T("A_WorldPlayScript") )] = _T("A_WorldPlayScript")
            #			mapPageList[pAttMng->GetPage( _T("A_SWProbSF") )] = _T("A_SWProbSF");
            mapPageList[pAttMng.GetPage( _T("A_PCConv") )] = _T("A_PCConv")
            mapPageList[pAttMng.GetPage( _T("A_CustomEvt") )] = _T("A_CustomEvt")
            mapPageList[pAttMng.GetPage( _T("A_Minormatch") )] = _T("A_Minormatch")
            mapPageList[pAttMng.GetPage( _T("A_Mudosa") )] = _T("A_Mudosa")
            mapPageList[pAttMng.GetPage( _T("A_PIDgn") )] = _T("A_PIDgn")
            mapPageList[pAttMng.GetPage( _T("A_TLQ") )] = _T("A_TLQ")
            #			mapPageList[pAttMng->GetPage( _T("A_DoSkill") )] = _T("A_DoSkill");
            #			mapPageList[pAttMng->GetPage( _T("A_TObjFriendly") )] = _T("A_TObjFriendly");
            mapPageList[pAttMng.GetPage( _T("A_BroadMsg") )] = _T("A_BroadMsg")
            mapPageList[pAttMng.GetPage( _T("A_MiniNarration") )] = _T("A_MiniNarration")
            mapPageList[pAttMng.GetPage( _T("A_RegCTiming") )] = _T("A_RegCTiming")
            mapPageList[pAttMng.GetPage( _T("A_ExcCGroup") )] = _T("A_ExcCGroup")
            mapPageList[pAttMng.GetPage( _T("A_SkipCont") )] = _T("A_SkipCont")
            #			mapPageList[pAttMng->GetPage( _T("A_ObjWPS") )] = _T("A_ObjWPS");
            mapPageList[pAttMng.GetPage( _T("A_Dojo") )] = _T("A_Dojo")

            mapSortedPageList.clear()
            for itPageList in range(mapPageList.begin(), mapPageList.end()):
                mapSortedPageList[ itPageList.second ] = itPageList.first

            clListBox: "COptionListBox" = None
            clDiag: "CEntityRegisterDiag" = None
            clDiag.SetListControl( clListBox )

            for itSortedPageList in range(mapSortedPageList.begin(), mapSortedPageList.end()):
                clDiag.AddAttrPage( itSortedPageList.second )

            if IDOK == clDiag.DoModal():
                pEditedPage = clDiag.GetEditedAttrPage()

                itPageList = mapPageList.find( pEditedPage )
                if itPageList != mapPageList.end():
                    AddEntity( itPageList.second, pEditedPage.GetAttr() )

                UpdateHeightInfo()
                GetDoc().OnShapeChange( self )
        elif eSEL_GROUP_TYPE_EXCEPTION == eGroupType:
            pGroup = GetDoc().GetSelGroup()
            if NTL_TS_EXCEPT_GIVEUP_ID == pGroup.tgID:
                mapPageList[pAttMng.GetPage( _T("A_QItem") )] = _T("A_QItem")
                mapPageList[pAttMng.GetPage( _T("A_Item") )] = _T("A_Item")
                mapPageList[pAttMng.GetPage( _T("A_ObjState") )] = _T("A_ObjState")
            elif NTL_TS_EXCEPT_TLIMT_GROUP_ID_BEGIN <= pGroup.tgID and pGroup.tgID < NTL_TS_EXCEPT_TLIMT_GROUP_ID_END:
                mapPageList[pAttMng.GetPage( _T("A_TSState") )] = _T("A_TSState")
            elif NTL_TS_EXCEPT_SERVER_GROUP_ID_BEGIN <= pGroup.tgID and pGroup.tgID < NTL_TS_EXCEPT_SERVER_GROUP_ID_END:
                mapPageList[pAttMng.GetPage( _T("A_TSState") )] = _T("A_TSState")
            elif NTL_TS_EXCEPT_CLIENT_GROUP_ID_BEGIN <= pGroup.tgID and pGroup.tgID < NTL_TS_EXCEPT_CLIENT_GROUP_ID_END:
                mapPageList[pAttMng.GetPage( _T("A_NPCConv") )] = _T("A_NPCConv")
                mapPageList[pAttMng.GetPage( _T("A_ObjConv") )] = _T("A_ObjConv")
                mapPageList[pAttMng.GetPage( _T("A_RegCTiming") )] = _T("A_RegCTiming")

            mapSortedPageList.clear()
            for itPageList in range(mapPageList.begin(), mapPageList.end()):
                mapSortedPageList[ itPageList.second ] = itPageList.first

            clListBox: "COptionListBox" = None
            clDiag: "CEntityRegisterDiag" = None
            clDiag.SetListControl( clListBox )

            for itSortedPageList in range(mapSortedPageList.begin(), mapSortedPageList.end()):
                clDiag.AddAttrPage( itSortedPageList.second )

            if IDOK == clDiag.DoModal():
                pEditedPage = clDiag.GetEditedAttrPage()

                itPageList = mapPageList.find( pEditedPage )
                if itPageList != mapPageList.end():
                    AddEntity( itPageList.second, pEditedPage.GetAttr() )

                UpdateHeightInfo()
                GetDoc().OnShapeChange( self )
    elif TS_TYPE_PC_TRIGGER_CS == dwProjMode:
        if eSEL_GROUP_TYPE_MAIN == eGroupType:
            #			mapPageList[pAttMng->GetPage( _T("A_Cine") )] = _T("A_Cine");
            mapPageList[pAttMng.GetPage( _T("A_Dir") )] = _T("A_Dir")
            #			mapPageList[pAttMng->GetPage( _T("A_ETimerS") )] = _T("A_ETimerS");
            #			mapPageList[pAttMng->GetPage( _T("A_ETimerE") )] = _T("A_ETimerE");
            #			mapPageList[pAttMng->GetPage( _T("A_InSSM") )] = _T("A_InSSM");
            #			mapPageList[pAttMng->GetPage( _T("A_Item") )] =	 _T("A_Item");
            mapPageList[pAttMng.GetPage( _T("A_NPCConv") )] = _T("A_NPCConv")
            #			mapPageList[pAttMng->GetPage( _T("A_OPCam") )] = _T("A_OPCam");
            #			mapPageList[pAttMng->GetPage( _T("A_QItem") )] = _T("A_QItem");
            #			mapPageList[pAttMng->GetPage( _T("A_RegQInfo") )] = _T("A_RegQInfo");
            #			mapPageList[pAttMng->GetPage( _T("A_SToCEvt") )] = _T("A_SToCEvt");
            mapPageList[pAttMng.GetPage( _T("A_TWaitTS") )] = _T("A_TWaitTS")
            #			mapPageList[pAttMng->GetPage( _T("A_TSState") )] = _T("A_TSState");
            mapPageList[pAttMng.GetPage( _T("A_Potal") )] = _T("A_Potal")
            #			mapPageList[pAttMng->GetPage( _T("A_ObjState") )] = _T("A_ObjState");
            #			mapPageList[pAttMng->GetPage( _T("A_ConcCheck") )] = _T("A_ConcCheck");
            mapPageList[pAttMng.GetPage( _T("A_ObjConv") )] = _T("A_ObjConv")
            mapPageList[pAttMng.GetPage( _T("A_Hint") )] = _T("A_Hint")
            mapPageList[pAttMng.GetPage( _T("A_SendSvrEvt") )] = _T("A_SendSvrEvt")
            mapPageList[pAttMng.GetPage( _T("A_TMQStage") )] = _T("A_TMQStage")
            mapPageList[pAttMng.GetPage( _T("A_OpenWindow") )] = _T("A_OpenWindow")
            mapPageList[pAttMng.GetPage( _T("A_TMQTimeBonus") )] = _T("A_TMQTimeBonus")
            mapPageList[pAttMng.GetPage( _T("A_BroadCast") )] = _T("A_BroadCast")
            mapPageList[pAttMng.GetPage( _T("A_DirIndicator") )] = _T("A_DirIndicator")
            #			mapPageList[pAttMng->GetPage( _T("A_OperateObject") )] = _T("A_OperateObject");
            mapPageList[pAttMng.GetPage( _T("A_Drop") )] = _T("A_Drop")
            #			mapPageList[pAttMng->GetPage( _T("A_RmvCoupon") )] = _T("A_RmvCoupon");
            #			mapPageList[pAttMng->GetPage( _T("A_Escort") )] = _T("A_Escort");
            mapPageList[pAttMng.GetPage( _T("A_TMQInfoShow") )] = _T("A_TMQInfoShow")
            #			mapPageList[pAttMng->GetPage( _T("A_WorldPlayScript") )] = _T("A_WorldPlayScript");
            #			mapPageList[pAttMng->GetPage( _T("A_SWProbSF") )] = _T("A_SWProbSF");
            mapPageList[pAttMng.GetPage( _T("A_PCConv") )] = _T("A_PCConv")
            mapPageList[pAttMng.GetPage( _T("A_CustomEvt") )] = _T("A_CustomEvt")
            mapPageList[pAttMng.GetPage( _T("A_Minormatch") )] = _T("A_Minormatch")
            mapPageList[pAttMng.GetPage( _T("A_Mudosa") )] = _T("A_Mudosa")
            mapPageList[pAttMng.GetPage( _T("A_PIDgn") )] = _T("A_PIDgn")
            mapPageList[pAttMng.GetPage( _T("A_TLQ") )] = _T("A_TLQ")
            #			mapPageList[pAttMng->GetPage( _T("A_DoSkill") )] = _T("A_DoSkill");
            #			mapPageList[pAttMng->GetPage( _T("A_TObjFriendly") )] = _T("A_TObjFriendly");
            mapPageList[pAttMng.GetPage( _T("A_BroadMsg") )] = _T("A_BroadMsg")
            mapPageList[pAttMng.GetPage( _T("A_MiniNarration") )] = _T("A_MiniNarration")
            #			mapPageList[pAttMng->GetPage( _T("A_RegCTiming") )] = _T("A_RegCTiming");
            #			mapPageList[pAttMng->GetPage( _T("A_ExcCGroup") )] = _T("A_ExcCGroup");
            #			mapPageList[pAttMng->GetPage( _T("A_SkipCont") )] = _T("A_SkipCont");
            #			mapPageList[pAttMng->GetPage( _T("A_ObjWPS") )] = _T("A_ObjWPS");
            mapPageList[pAttMng.GetPage( _T("A_Dojo") )] = _T("A_Dojo")

            mapSortedPageList.clear()
            for itPageList in range(mapPageList.begin(), mapPageList.end()):
                mapSortedPageList[ itPageList.second ] = itPageList.first

            clListBox: "COptionListBox" = None
            clDiag: "CEntityRegisterDiag" = None
            clDiag.SetListControl( clListBox )

            for itSortedPageList in range(mapSortedPageList.begin(), mapSortedPageList.end()):
                clDiag.AddAttrPage( itSortedPageList.second )

            if IDOK == clDiag.DoModal():
                pEditedPage = clDiag.GetEditedAttrPage()

                itPageList = mapPageList.find( pEditedPage )
                if itPageList != mapPageList.end():
                    AddEntity( itPageList.second, pEditedPage.GetAttr() )

                UpdateHeightInfo()
                GetDoc().OnShapeChange( self )
        elif eSEL_GROUP_TYPE_EXCEPTION == eGroupType:
            AfxMessageBox( _T("There are no entities that can be registered") )
    elif TS_TYPE_OBJECT_TRIGGER_S == dwProjMode:
        if eSEL_GROUP_TYPE_MAIN == eGroupType:
            #			mapPageList[pAttMng->GetPage( _T("A_Cine") )] = _T("A_Cine");
            mapPageList[pAttMng.GetPage( _T("A_Dir") )] = _T("A_Dir")
            mapPageList[pAttMng.GetPage( _T("A_ETimerS") )] = _T("A_ETimerS")
            mapPageList[pAttMng.GetPage( _T("A_ETimerE") )] = _T("A_ETimerE")
            #			mapPageList[pAttMng->GetPage( _T("A_InSSM") )] = _T("A_InSSM");
            mapPageList[pAttMng.GetPage( _T("A_Item") )] = _T("A_Item")
            #			mapPageList[pAttMng->GetPage( _T("A_NPCConv") )] = _T("A_NPCConv");
            #			mapPageList[pAttMng->GetPage( _T("A_OPCam") )] = _T("A_OPCam");
            mapPageList[pAttMng.GetPage( _T("A_QItem") )] = _T("A_QItem")
            #			mapPageList[pAttMng->GetPage( _T("A_RegQInfo") )] = _T("A_RegQInfo");
            #			mapPageList[pAttMng->GetPage( _T("A_SToCEvt") )] = _T("A_SToCEvt");
            mapPageList[pAttMng.GetPage( _T("A_TWaitTS") )] = _T("A_TWaitTS")
            #			mapPageList[pAttMng->GetPage( _T("A_TSState") )] = _T("A_TSState");
            mapPageList[pAttMng.GetPage( _T("A_Potal") )] = _T("A_Potal")
            mapPageList[pAttMng.GetPage( _T("A_ObjState") )] = _T("A_ObjState")
            mapPageList[pAttMng.GetPage( _T("A_ConcCheck") )] = _T("A_ConcCheck")
            mapPageList[pAttMng.GetPage( _T("A_ObjConv") )] = _T("A_ObjConv")
            #			mapPageList[pAttMng->GetPage( _T("A_Hint") )] = _T("A_Hint");
            mapPageList[pAttMng.GetPage( _T("A_SendSvrEvt") )] = _T("A_SendSvrEvt")
            mapPageList[pAttMng.GetPage( _T("A_TMQStage") )] = _T("A_TMQStage")
            #			mapPageList[pAttMng->GetPage( _T("A_OpenWindow") )] = _T("A_OpenWindow");
            mapPageList[pAttMng.GetPage( _T("A_TMQTimeBonus") )] = _T("A_TMQTimeBonus")
            mapPageList[pAttMng.GetPage( _T("A_BroadCast") )] = _T("A_BroadCast")
            mapPageList[pAttMng.GetPage( _T("A_DirIndicator") )] = _T("A_DirIndicator")
            mapPageList[pAttMng.GetPage( _T("A_OperateObject") )] = _T("A_OperateObject")
            mapPageList[pAttMng.GetPage( _T("A_Drop") )] = _T("A_Drop")
            mapPageList[pAttMng.GetPage( _T("A_RmvCoupon") )] = _T("A_RmvCoupon")
            #			mapPageList[pAttMng->GetPage( _T("A_Escort") )] = _T("A_Escort");
            mapPageList[pAttMng.GetPage( _T("A_TMQInfoShow") )] = _T("A_TMQInfoShow")
            #			mapPageList[pAttMng->GetPage( _T("A_WorldPlayScript") )] = _T("A_WorldPlayScript");
            #			mapPageList[pAttMng->GetPage( _T("A_SWProbSF") )] = _T("A_SWProbSF");
            mapPageList[pAttMng.GetPage( _T("A_PCConv") )] = _T("A_PCConv")
            mapPageList[pAttMng.GetPage( _T("A_CustomEvt") )] = _T("A_CustomEvt")
            #			mapPageList[pAttMng->GetPage( _T("A_Minormatch") )] = _T("A_Minormatch");
            #			mapPageList[pAttMng->GetPage( _T("A_Mudosa") )] = _T("A_Mudosa");
            mapPageList[pAttMng.GetPage( _T("A_PIDgn") )] = _T("A_PIDgn")
            mapPageList[pAttMng.GetPage( _T("A_TLQ") )] = _T("A_TLQ")
            #			mapPageList[pAttMng->GetPage( _T("A_DoSkill") )] = _T("A_DoSkill");
            mapPageList[pAttMng.GetPage( _T("A_TObjFriendly") )] = _T("A_TObjFriendly")
            mapPageList[pAttMng.GetPage( _T("A_BroadMsg") )] = _T("A_BroadMsg")
            mapPageList[pAttMng.GetPage( _T("A_MiniNarration") )] = _T("A_MiniNarration")
            #			mapPageList[pAttMng->GetPage( _T("A_RegCTiming") )] = _T("A_RegCTiming");
            #			mapPageList[pAttMng->GetPage( _T("A_ExcCGroup") )] = _T("A_ExcCGroup");
            #			mapPageList[pAttMng->GetPage( _T("A_SkipCont") )] = _T("A_SkipCont");
            mapPageList[pAttMng.GetPage( _T("A_ObjWPS") )] = _T("A_ObjWPS")
            #			mapPageList[pAttMng->GetPage( _T("A_Dojo") )] = _T("A_Dojo");

            mapSortedPageList.clear()
            for itPageList in range(mapPageList.begin(), mapPageList.end()):
                mapSortedPageList[ itPageList.second ] = itPageList.first

            clListBox: "COptionListBox" = None
            clDiag: "CEntityRegisterDiag" = None
            clDiag.SetListControl( clListBox )

            for itSortedPageList in range(mapSortedPageList.begin(), mapSortedPageList.end()):
                clDiag.AddAttrPage( itSortedPageList.second )

            if IDOK == clDiag.DoModal():
                pEditedPage = clDiag.GetEditedAttrPage()

                itPageList = mapPageList.find( pEditedPage )
                if itPageList != mapPageList.end():
                    AddEntity( itPageList.second, pEditedPage.GetAttr() )

                UpdateHeightInfo()
                GetDoc().OnShapeChange( self )
        elif eSEL_GROUP_TYPE_EXCEPTION == eGroupType:
            pGroup = GetDoc().GetSelGroup()
            if NTL_TS_EXCEPT_GIVEUP_ID == pGroup.tgID:
                mapPageList[pAttMng.GetPage( _T("A_QItem") )] = _T("A_QItem")
                mapPageList[pAttMng.GetPage( _T("A_Item") )] = _T("A_Item")
            elif NTL_TS_EXCEPT_TLIMT_GROUP_ID_BEGIN <= pGroup.tgID and pGroup.tgID < NTL_TS_EXCEPT_TLIMT_GROUP_ID_END:
                mapPageList[pAttMng.GetPage( _T("A_TSState") )] = _T("A_TSState")
            elif NTL_TS_EXCEPT_SERVER_GROUP_ID_BEGIN <= pGroup.tgID and pGroup.tgID < NTL_TS_EXCEPT_SERVER_GROUP_ID_END:
                mapPageList[pAttMng.GetPage( _T("A_TSState") )] = _T("A_TSState")
                mapPageList[pAttMng.GetPage( _T("A_DoSkill") )] = _T("A_DoSkill")
            elif NTL_TS_EXCEPT_CLIENT_GROUP_ID_BEGIN <= pGroup.tgID and pGroup.tgID < NTL_TS_EXCEPT_CLIENT_GROUP_ID_END:
                pass  # TODO(snake): port the rest of this

            mapSortedPageList.clear()
            for itPageList in range(mapPageList.begin(), mapPageList.end()):
                mapSortedPageList[ itPageList.second ] = itPageList.first

            clListBox: "COptionListBox" = None
            clDiag: "CEntityRegisterDiag" = None
            clDiag.SetListControl( clListBox )

            for itSortedPageList in range(mapSortedPageList.begin(), mapSortedPageList.end()):
                clDiag.AddAttrPage( itSortedPageList.second )

            if IDOK == clDiag.DoModal():
                pEditedPage = clDiag.GetEditedAttrPage()

                itPageList = mapPageList.find( pEditedPage )
                if itPageList != mapPageList.end():
                    AddEntity( itPageList.second, pEditedPage.GetAttr() )

                UpdateHeightInfo()
                GetDoc().OnShapeChange( self )

def GetProperty(self, clProperty) -> None:
    clProperty.m_defProperty["cid"] = m_strContId
