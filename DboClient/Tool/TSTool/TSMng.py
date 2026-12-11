# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/TSMng.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/TSMng.cpp` (569 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from TSMng import *  # noqa: F403 (it is fine)
from TSTrigger import *  # noqa: F403 (it is fine)
from Shape_GEntityCont import *  # noqa: F403 (it is fine)
from Shape_Link import *  # noqa: F403 (it is fine)
from AttrEntityMng import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "bool":
    return CDboTSMain.Create()

def Delete(self) -> None:
    CDboTSMain.Delete()

def CreateTrigger(self, pTSTrigger) -> "CNtlTSTrigger":
    Pos: "POSITION" = None
    clProperty: "CNtlTSScrProperty" = None

    #////////////////////////////////////////////////////////////////////////
    # 트리거 생성 및 정보 설정 //////////////////////////////////////////////
    #////////////////////////////////////////////////////////////////////////
    pTrigger = m_pEntityFactory.CreateObj( "CNtlTSTrigger" )

    strValue = pTSTrigger.GetAttr( _T("tid") )
    pTrigger.SetID( strValue.IsEmpty() ? NTL_TS_T_ID_INVALID : atoi( strValue.GetString() ) )
    pTrigger.SetRepeatQuest( atoi( pTSTrigger.GetAttr( _T("rq") ).GetString() ) == 1 ? True : False )
    pTrigger.SetShareQuest( atoi( pTSTrigger.GetAttr( _T("sq") ).GetString() ) == 1 ? True : False )
    pTrigger.SetOutStateMsg( atoi( pTSTrigger.GetAttr( _T("sm") ).GetString() ) == 1 ? True : False )
    pTrigger.SetTitle( atoi( pTSTrigger.GetAttr( _T("title") ).GetString() ) )
    #////////////////////////////////////////////////////////////////////////


    #////////////////////////////////////////////////////////////////////////
    # 메인 그룹 생성 및 정보 설정 ///////////////////////////////////////////
    #////////////////////////////////////////////////////////////////////////
    pMainGroup = m_pEntityFactory.CreateObj( "CNtlTSGroup" )

    # 자체 속성
    pMainGroup.SetID( pTSTrigger.GetMainGroup().tgID )

    # 자식 속성
    while True:  # was: for(Pos = pTSTrigger->GetMainGroup()->ContainerLayer.GetTailPosition(); Pos != NULL;)  TODO(snake): figure out what this loop does
        pShape = DYNAMIC_DOWNCAST( CShape_GEntityCont, pTSTrigger.GetMainGroup().ContainerLayer.GetPrev( Pos ) )

        if None == pShape:
            continue

        #////////////////////////////////////////////////////////////////////////
        # 컨테이너
        #////////////////////////////////////////////////////////////////////////
        clProperty.Clear()
        pShape.GetProperty( clProperty )

        pCont = m_pEntityFactory.CreateObj( GetAttrEntityMng().GetName( pShape.GetContType() ).GetString() )
        pCont.ApplyScriptDataForScript( clProperty )

        pMainGroup.AttachChildCont( pCont )
        pCont.SetParent( pMainGroup )

        #////////////////////////////////////////////////////////////////////////
        # 엔티티
        #////////////////////////////////////////////////////////////////////////
        const CArray<CShape_GEntityCont.sENTITY, const CShape_GEntityCont.sENTITY&>& List = pShape.GetEntityList()
        for i in range(0, List.GetSize()):
            clProperty.Clear()
            pShape.GetEntityProperty( i, clProperty )

            pEntity = m_pEntityFactory.CreateObj( GetAttrEntityMng().GetName( List[i].strType ).GetString() )
            pEntity.ApplyScriptDataForScript( clProperty )

            pCont.AttachChildEntity( pEntity )
            pEntity.SetParent( pCont )

    pTrigger.AttachGroup( pMainGroup )
    pMainGroup.SetParent( pTrigger )

    while True:  # was: for(Pos = pTSTrigger->GetMainGroup()->LinkLayer.GetTailPosition(); Pos != NULL;)  TODO(snake): figure out what this loop does
        pShape = pTSTrigger.GetMainGroup().LinkLayer.GetPrev( Pos )

        if None == DYNAMIC_DOWNCAST( CShape_GEntityCont, pShape.GetSrcAnchor().pShape ) or None == DYNAMIC_DOWNCAST( CShape_GEntityCont, pShape.GetDestAnchor().pShape ):
            continue

        tcSrcID = (pShape.GetSrcAnchor().pShape).GetContID()
        tcDestID = (pShape.GetDestAnchor().pShape).GetContID()

        eBType = pShape.GetBranchType()

        pSrcCont = pTrigger.GetGroup( NTL_TS_MAIN_GROUP_ID ).GetChildCont( tcSrcID )
        pDestCont = pTrigger.GetGroup( NTL_TS_MAIN_GROUP_ID ).GetChildCont( tcDestID )

        pDestCont.AttachPrevLink( tcSrcID )

        match pSrcCont.GetEntityType():
            case DBO_CONT_TYPE_ID_CONT_GCOND:
                if CShape_Link.eBRANCH_TYPE_YES == eBType:
                    (pSrcCont).AttachYesLinkID( tcDestID )
            elif CShape_Link.eBRANCH_TYPE_NO == eBType:
                (pSrcCont).AttachNoLinkID( tcDestID )
            else:
                strMsg: "CString" = None
                strMsg.Format( _T("The link is invalid. [%d, %d]"), eBType, pTrigger.GetID() )
                AfxMessageBox( strMsg.GetString() )
            break
            case DBO_CONT_TYPE_ID_CONT_START:
                if CShape_Link.eBRANCH_TYPE_YES == eBType:
                    (pSrcCont).AttachYesLinkID( tcDestID )
            elif CShape_Link.eBRANCH_TYPE_NO == eBType:
                (pSrcCont).AttachNoLinkID( tcDestID )
            else:
                strMsg: "CString" = None
                strMsg.Format( _T("The link is invalid. [%d, %d]"), eBType, pTrigger.GetID() )
                AfxMessageBox( strMsg.GetString() )
            break
            case DBO_CONT_TYPE_ID_CONT_GACT:
                if CShape_Link.eBRANCH_TYPE_DEFAULT == eBType:
                    (pSrcCont).AttachNextLink( tcDestID )
            elif CShape_Link.eBRANCH_TYPE_ERROR == eBType:
                (pSrcCont).AttachErrorLink( tcDestID )
            else:
                strMsg: "CString" = None
                strMsg.Format( _T("The link is invalid. [%d, %d]"), eBType, pTrigger.GetID() )
                AfxMessageBox( strMsg.GetString() )
            break
            case DBO_CONT_TYPE_ID_CONT_REWARD:
                if CShape_Link.eBRANCH_TYPE_DEFAULT == eBType:
                    (pSrcCont).AttachNextLink( tcDestID )
            elif CShape_Link.eBRANCH_TYPE_NO == eBType:
                (pSrcCont).AttachCancelLink( tcDestID )
            else:
                strMsg: "CString" = None
                strMsg.Format( _T("The link is invalid. [%d, %d]"), eBType, pTrigger.GetID() )
                AfxMessageBox( strMsg.GetString() )
            break
            case DBO_CONT_TYPE_ID_CONT_END:
                strMsg: "CString" = None
                strMsg.Format( _T("The link is invalid. [%d, %d]"), eBType, pTrigger.GetID() )
                AfxMessageBox( strMsg.GetString() )
            break
            case DBO_CONT_TYPE_ID_CONT_USERSEL:
                if CShape_Link.eBRANCH_TYPE_DEFAULT == eBType:
                    (pSrcCont).AttachNextLink( tcDestID, atoi( pShape.GetBranchName().GetString() ) )
            elif CShape_Link.eBRANCH_TYPE_NO == eBType:
                (pSrcCont).SetCancelLink( tcDestID )
            elif CShape_Link.eBRANCH_TYPE_LOGIN == eBType:
                (pSrcCont).SetLogInLink( tcDestID )
            else:
                strMsg: "CString" = None
                strMsg.Format( _T("The link is invalid. [%d, %d]"), eBType, pTrigger.GetID() )
                AfxMessageBox( strMsg.GetString() )
            break
            case DBO_CONT_TYPE_ID_CONT_NARRATION:
                if CShape_Link.eBRANCH_TYPE_YES == eBType:
                    (pSrcCont).SetOkLink( tcDestID )
            elif CShape_Link.eBRANCH_TYPE_NO == eBType:
                (pSrcCont).SetCancelLink( tcDestID )
            elif CShape_Link.eBRANCH_TYPE_LOGIN == eBType:
                (pSrcCont).SetLogInLink( tcDestID )
            else:
                strMsg: "CString" = None
                strMsg.Format( _T("The link is invalid. [%d, %d]"), eBType, pTrigger.GetID() )
                AfxMessageBox( strMsg.GetString() )
            break
            case DBO_CONT_TYPE_ID_CONT_PROPOSAL:
                if CShape_Link.eBRANCH_TYPE_YES == eBType:
                    (pSrcCont).SetOkLink( tcDestID )
            elif CShape_Link.eBRANCH_TYPE_NO == eBType:
                (pSrcCont).SetCancelLink( tcDestID )
            else:
                strMsg: "CString" = None
                strMsg.Format( _T("The link is invalid. [%d, %d]"), eBType, pTrigger.GetID() )
                AfxMessageBox( strMsg.GetString() )
            break
            case DBO_CONT_TYPE_ID_CONT_SWITCH:
                if CShape_Link.eBRANCH_TYPE_DEFAULT == eBType:
                    (pSrcCont).AttachNextLink( tcDestID, atoi( pShape.GetBranchName().GetString() ) )
            else:
                strMsg: "CString" = None
                strMsg.Format( _T("The link is invalid. [%d, %d]"), eBType, pTrigger.GetID() )
                AfxMessageBox( strMsg.GetString() )
            break
            case DBO_CONT_TYPE_ID_CONT_UNIFIED_NARRATION:
                if CShape_Link.eBRANCH_TYPE_YES == eBType:
                    (pSrcCont).SetOkLink( tcDestID )
            elif CShape_Link.eBRANCH_TYPE_NO == eBType:
                (pSrcCont).SetCancelLink( tcDestID )
            elif CShape_Link.eBRANCH_TYPE_LOGIN == eBType:
                (pSrcCont).SetLogInLink( tcDestID )
            else:
                strMsg: "CString" = None
                strMsg.Format( _T("The link is invalid. [%d, %d]"), eBType, pTrigger.GetID() )
                AfxMessageBox( strMsg.GetString() )
            break
    #////////////////////////////////////////////////////////////////////////


    #////////////////////////////////////////////////////////////////////////
    # 예외 그룹 생성 및 정보 설정 ///////////////////////////////////////////
    #////////////////////////////////////////////////////////////////////////
    pExceptionGroup: "CNtlTSGroup" = None
    nSize = pTSTrigger.GetExceptionGroupCnt()
    for i in range(0, nSize):
        pExceptionGroup = m_pEntityFactory.CreateObj( "CNtlTSGroup" )

        # 자체 속성
        pExceptionGroup.SetID( pTSTrigger.GetExceptionGroup( i ).tgID )

        # 자식 속성
        while True:  # was: for(Pos = pTSTrigger->GetExceptionGroup( i )->ContainerLayer.GetTailPosition(); Pos != NULL;)  TODO(snake): figure out what this loop does
            pShape = DYNAMIC_DOWNCAST( CShape_GEntityCont, pTSTrigger.GetExceptionGroup( i ).ContainerLayer.GetPrev( Pos ) )

            if None == pShape:
                continue

            #////////////////////////////////////////////////////////////////////////
            # 컨테이너
            #////////////////////////////////////////////////////////////////////////
            clProperty.Clear()
            pShape.GetProperty( clProperty )

            pCont = m_pEntityFactory.CreateObj( GetAttrEntityMng().GetName( pShape.GetContType() ).GetString() )
            pCont.ApplyScriptDataForScript( clProperty )

            pExceptionGroup.AttachChildCont( pCont )
            pCont.SetParent( pExceptionGroup )

            #////////////////////////////////////////////////////////////////////////
            # 엔티티
            #////////////////////////////////////////////////////////////////////////
            const CArray<CShape_GEntityCont.sENTITY, const CShape_GEntityCont.sENTITY&>& List = pShape.GetEntityList()
            for i in range(0, List.GetSize()):
                clProperty.Clear()
                pShape.GetEntityProperty( i, clProperty )

                pEntity = m_pEntityFactory.CreateObj( GetAttrEntityMng().GetName( List[i].strType ).GetString() )
                pEntity.ApplyScriptDataForScript( clProperty )

                pCont.AttachChildEntity( pEntity )
                pEntity.SetParent( pCont )

        pTrigger.AttachGroup( pExceptionGroup )
        pExceptionGroup.SetParent( pTrigger )

        while True:  # was: for(Pos = pTSTrigger->GetExceptionGroup( i )->LinkLayer.GetTailPosition(); Pos != NULL;)  TODO(snake): figure out what this loop does
            pShape = pTSTrigger.GetExceptionGroup( i ).LinkLayer.GetPrev( Pos )

            if None == DYNAMIC_DOWNCAST( CShape_GEntityCont, pShape.GetSrcAnchor().pShape ) or None == DYNAMIC_DOWNCAST( CShape_GEntityCont, pShape.GetDestAnchor().pShape ):
                continue

            tcSrcID = (pShape.GetSrcAnchor().pShape).GetContID()
            tcDestID = (pShape.GetDestAnchor().pShape).GetContID()

            eBType = pShape.GetBranchType()

            pSrcCont = pTrigger.GetGroup( pExceptionGroup.GetID() ).GetChildCont( tcSrcID )
            pDestCont = pTrigger.GetGroup( pExceptionGroup.GetID() ).GetChildCont( tcDestID )

            pDestCont.AttachPrevLink( tcSrcID )

            match pSrcCont.GetEntityType():
                case DBO_CONT_TYPE_ID_CONT_GCOND:
                    if CShape_Link.eBRANCH_TYPE_YES == eBType:
                        (pSrcCont).AttachYesLinkID( tcDestID )
                elif CShape_Link.eBRANCH_TYPE_NO == eBType:
                    (pSrcCont).AttachNoLinkID( tcDestID )
                else:
                    strMsg: "CString" = None
                    strMsg.Format( _T("The link is invalid. [%d, %d]"), eBType, pTrigger.GetID() )
                    AfxMessageBox( strMsg.GetString() )
                break
                case DBO_CONT_TYPE_ID_CONT_START:
                    if CShape_Link.eBRANCH_TYPE_YES == eBType:
                        (pSrcCont).AttachYesLinkID( tcDestID )
                elif CShape_Link.eBRANCH_TYPE_NO == eBType:
                    (pSrcCont).AttachNoLinkID( tcDestID )
                else:
                    strMsg: "CString" = None
                    strMsg.Format( _T("The link is invalid. [%d, %d]"), eBType, pTrigger.GetID() )
                    AfxMessageBox( strMsg.GetString() )
                break
                case DBO_CONT_TYPE_ID_CONT_GACT:
                    if CShape_Link.eBRANCH_TYPE_DEFAULT == eBType:
                        (pSrcCont).AttachNextLink( tcDestID )
                elif CShape_Link.eBRANCH_TYPE_ERROR == eBType:
                    (pSrcCont).AttachErrorLink( tcDestID )
                else:
                    strMsg: "CString" = None
                    strMsg.Format( _T("The link is invalid. [%d, %d]"), eBType, pTrigger.GetID() )
                    AfxMessageBox( strMsg.GetString() )
                break
                case DBO_CONT_TYPE_ID_CONT_REWARD:
                    if CShape_Link.eBRANCH_TYPE_DEFAULT == eBType:
                        (pSrcCont).AttachNextLink( tcDestID )
                elif CShape_Link.eBRANCH_TYPE_NO == eBType:
                    (pSrcCont).AttachCancelLink( tcDestID )
                else:
                    strMsg: "CString" = None
                    strMsg.Format( _T("The link is invalid. [%d, %d]"), eBType, pTrigger.GetID() )
                    AfxMessageBox( strMsg.GetString() )
                break
                case DBO_CONT_TYPE_ID_CONT_END:
                    strMsg: "CString" = None
                    strMsg.Format( _T("The link is invalid. [%d, %d]"), eBType, pTrigger.GetID() )
                    AfxMessageBox( strMsg.GetString() )
                break
                case DBO_CONT_TYPE_ID_CONT_USERSEL:
                    if CShape_Link.eBRANCH_TYPE_DEFAULT == eBType:
                        (pSrcCont).AttachNextLink( tcDestID, atoi( pShape.GetBranchName().GetString() ) )
                elif CShape_Link.eBRANCH_TYPE_NO == eBType:
                    (pSrcCont).SetCancelLink( tcDestID )
                elif CShape_Link.eBRANCH_TYPE_LOGIN == eBType:
                    (pSrcCont).SetLogInLink( tcDestID )
                else:
                    strMsg: "CString" = None
                    strMsg.Format( _T("The link is invalid. [%d, %d]"), eBType, pTrigger.GetID() )
                    AfxMessageBox( strMsg.GetString() )
                break
                case DBO_CONT_TYPE_ID_CONT_NARRATION:
                    if CShape_Link.eBRANCH_TYPE_YES == eBType:
                        (pSrcCont).SetOkLink( tcDestID )
                elif CShape_Link.eBRANCH_TYPE_NO == eBType:
                    (pSrcCont).SetCancelLink( tcDestID )
                elif CShape_Link.eBRANCH_TYPE_LOGIN == eBType:
                    (pSrcCont).SetLogInLink( tcDestID )
                else:
                    strMsg: "CString" = None
                    strMsg.Format( _T("The link is invalid. [%d, %d]"), eBType, pTrigger.GetID() )
                    AfxMessageBox( strMsg.GetString() )
                break
                case DBO_CONT_TYPE_ID_CONT_PROPOSAL:
                    if CShape_Link.eBRANCH_TYPE_YES == eBType:
                        (pSrcCont).SetOkLink( tcDestID )
                elif CShape_Link.eBRANCH_TYPE_NO == eBType:
                    (pSrcCont).SetCancelLink( tcDestID )
                else:
                    strMsg: "CString" = None
                    strMsg.Format( _T("The link is invalid. [%d, %d]"), eBType, pTrigger.GetID() )
                    AfxMessageBox( strMsg.GetString() )
                break
                case DBO_CONT_TYPE_ID_CONT_SWITCH:
                    if CShape_Link.eBRANCH_TYPE_DEFAULT == eBType:
                        (pSrcCont).AttachNextLink( tcDestID, atoi( pShape.GetBranchName().GetString() ) )
                else:
                    strMsg: "CString" = None
                    strMsg.Format( _T("The link is invalid. [%d, %d]"), eBType, pTrigger.GetID() )
                    AfxMessageBox( strMsg.GetString() )
                break
                case DBO_CONT_TYPE_ID_CONT_UNIFIED_NARRATION:
                    if CShape_Link.eBRANCH_TYPE_YES == eBType:
                        (pSrcCont).SetOkLink( tcDestID )
                elif CShape_Link.eBRANCH_TYPE_NO == eBType:
                    (pSrcCont).SetCancelLink( tcDestID )
                elif CShape_Link.eBRANCH_TYPE_LOGIN == eBType:
                    (pSrcCont).SetLogInLink( tcDestID )
                else:
                    strMsg: "CString" = None
                    strMsg.Format( _T("The link is invalid. [%d, %d]"), eBType, pTrigger.GetID() )
                    AfxMessageBox( strMsg.GetString() )
                break
    #////////////////////////////////////////////////////////////////////////

    return pTrigger

def DeleteTrigger(self, pNTLTrigger) -> None:
    m_pEntityFactory.DeleteObj( (CNtlTSScrObject*&)pNTLTrigger )

def LoadLog(self) -> "bool":
    UnloadLog()

    m_pLog = CNtlTSLog
    CNtlTSLog.Register( m_pLog )

    return True

def UnloadLog(self) -> None:
    if m_pLog:
        CNtlTSLog.Unregister()
        del m_pLog
        m_pLog = 0

def LoadFactories(self) -> "bool":
    UnloadFactories()

    # Entity factory 생성
    m_pEntityFactory = CDboTSEntityFactory
    m_pEntityFactory.RegisterEntityType()

    return True

def UnloadFactories(self) -> None:
    if m_pUIFactory:
        del m_pUIFactory
        m_pUIFactory = 0
