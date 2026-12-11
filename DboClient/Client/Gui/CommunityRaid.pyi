# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/CommunityRaid.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/CommunityRaid.h` (68 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: ScouterGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2006. 9. 13S
# Abstract		:
#
# Desc: Community-related dialog form
# Each page content is set according to PageType
# Messages and events are also passed to the active Page.
#
# #pragma once
#
# #include "NtlPLGui.h"
# #include "ItemSlot.h"
# #include "ceventhandler.h"
#
# #include "CommunityBase.h"
# #include "gui_panel.h"
#
# class CCommunityGui : public CCommunityBase
# {
# public:
#
# enum eCommunityPageType
# {
# PAGETYPE_PARTY,
# PAGETYPE_GUILD,
# PAGETYPE_RAID
# };
#
# CCommunityGui();
# CCommunityGui(const RwChar* pName);
# virtual ~CCommunityGui();
#
# VOID		Init();
# RwBool		Create();
# VOID		Destroy();
#
# RwInt32		SwitchDialog(bool bOpen);			///< DialogManager에서의 Open/Close
#
# protected:
# virtual VOID	HandleEvents( RWS::CMsg &msg );
#
# VOID			OnPaint();
#
# VOID			OnMouseDown(const CKey& key);
# VOID			OnMouseUp(const CKey& key);
# VOID			OnMouseMove(RwInt32 nFlags, RwInt32 nX, RwInt32 nY);
# VOID			OnMouseLeave(gui::CComponent* pComponent);
#
# protected:
# gui::CSlot			m_slotMouseDown;
# gui::CSlot			m_slotMouseUp;
# gui::CSlot			m_slotMouseMove;
# gui::CSlot			m_slotMouseLeave;
# gui::CSlot			m_slotPaint;
#
# RwInt32				m_iMouseDownSlot;			///< 마우스로 눌린 슬롯의 인덱스
#
# RwInt32				m_iPageType;				///< 현재의 페이지 타입
#
# CItemSlot			m_slot;						///< 슬롯
#
# gui::CPanel*		m_pSlotFocusEffect;			///< 슬롯 포커스 이펙트
# };
