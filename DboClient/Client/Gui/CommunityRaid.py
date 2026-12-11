# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/CommunityRaid.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/CommunityRaid.cpp` (108 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from CommunityRaid import *  # noqa: F403 (it is fine)
#
# #include "ItemTable.h"
# #include "NtlDebug.h"
# #include "NtlPLGuiManager.h"
# #include "InfoWndManager.h"
# #include "IconMoveManager.h"
#
# #include "DboGlobal.h"
# #include "DboEventGenerator.h"
# #include "DialogManager.h"
#
# CCommunityGui::CCommunityGui()
# {
# Init();
# }
#
# CCommunityGui::CCommunityGui(const RwChar* pName)
# :CNtlPLGui(pName)
# {
# Init();
# }
#
# CCommunityGui::~CCommunityGui()
# {
# Destroy();
# }
#
# VOID CCommunityGui::Init()
# {
# m_iMouseDownSlot = -1;
#
# m_pSlotFocusEffect = NULL;
# }
#
# RwBool CCommunityGui::Create()
# {
# NTL_FUNCTION( "CCommunityGui::Create" );
# /*
# if(!CNtlPLGui::Create("gui\\ScouterSlot.rsr", "gui\\ScouterSlot.srf", "gui\\ScouterSlot.frm"))
# NTL_RETURN(FALSE);
#
# CNtlPLGui::CreateComponents(CNtlPLGuiManager::GetInstance()->GetGuiManager());
#
# m_pThis = (gui::CDialog*)GetComponent("dlgMain");
#
# // 슬롯 포커스 이펙트
# m_pSlotFocusEffect = (gui::CPanel*)GetComponent("SlotEffect");
# m_pSlotFocusEffect->Enable(false);
#
# // sig
# m_slotMouseDown		= m_pThis->SigMouseDown().Connect( this, &CCommunityGui::OnMouseDown );
# m_slotMouseUp		= m_pThis->SigMouseUp().Connect( this, &CCommunityGui::OnMouseUp );
# m_slotMouseMove		= m_pThis->SigMouseMove().Connect( this, &CCommunityGui::OnMouseMove );
# m_slotMouseLeave	= m_pThis->SigMouseLeave().Connect( this, &CCommunityGui::OnMouseLeave );
# m_slotPaint			= m_pThis->SigPaint().Connect( this, &CCommunityGui::OnPaint );
#
# NTL_RETURN(TRUE);
# }
#
# VOID CCommunityGui::Destroy()
# {
# NTL_FUNCTION("CExpGui::Destroy");
#
# m_slot.Destroy();
#
# CNtlPLGui::DestroyComponents();
# CNtlPLGui::Destroy();
#
# NTL_RETURNVOID();
# }
#
# VOID CCommunityGui::OnMouseDown(const CKey& key)
# {
# }
#
# VOID CCommunityGui::OnMouseUp(const CKey& key)
# {
# }
#
# VOID CCommunityGui::OnMouseMove(RwInt32 nFlags, RwInt32 nX, RwInt32 nY)
# {
# }
#
# VOID CCommunityGui::OnMouseLeave(gui::CComponent* pComponent)
# {
# m_slot.ClickEffect(false);
# GetInfoWndManager()->ShowInfoWindow( FALSE );
# }
#
# VOID CCommunityGui::OnPaint()
# {
# m_slot.Paint();
# }
#
# RwInt32 CCommunityGui::SwitchDialog(bool bOpen)
# {
# Show(bOpen);
# return 1;
# }
#
# VOID CCommunityGui::HandleEvents( RWS::CMsg &msg )
# {
# NTL_FUNCTION("CCommunityParty::HandleEvents");
# NTL_RETURNVOID();
# }
