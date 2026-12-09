/******************************************************************************
* File			: ChipFusionGui.h
* Abstract		: Chip Fusion window of the scouter merchants
*****************************************************************************
* Desc			: three chips of one level are fused into one chip of the next level.
*				  The window is built in code (no .frm); it only pre-checks with
*				  ChipFusionPolicy.h, the server decides everything.
*****************************************************************************/

#ifndef __CHIP_FUSION_GUI_H__
#define __CHIP_FUSION_GUI_H__

#pragma once

#include "ceventhandler.h"
#include "NtlPLGui.h"
#include "NtlSLDef.h"
#include "SlotGui.h"
#include "ChipFusionPolicy.h"

struct sGU_CHIP_FUSION_RES;
class CNtlSobItem;

class CChipFusionGui : public CNtlPLGui, public RWS::CEventHandler
{
public:
	enum { INPUTS = chip_fusion_policy::INPUT_COUNT };

	CChipFusionGui(const RwChar* pName);
	~CChipFusionGui(VOID);

	static CChipFusionGui* GetInstance(VOID) { return m_pInstance; }

	RwBool		Create(VOID);
	VOID		Destroy(VOID);

	RwInt32		SwitchDialog(bool bOpen);
	VOID		HandleEvents(RWS::CMsg& msg);

	// right click on a bag item while the window is open: the chip goes to the first free slot
	bool		AutoPlace(SERIAL_HANDLE hItem);
	VOID		OnResult(const sGU_CHIP_FUSION_RES* pRes);

private:
	CNtlSobItem*	GetItem(SERIAL_HANDLE hItem);
	RwUInt32		SlotChip(int nSlot);
	int				HitSlot(int nX, int nY);
	bool			TrySelect(int nSlot, SERIAL_HANDLE hItem);
	VOID			ClearSlot(int nSlot);
	VOID			ClearAll(VOID);
	VOID			LockBagIcon(int nSlot, CNtlSobItem* pItem, bool bLock);
	VOID			SetStatus(const WCHAR* text, COLORREF col);
	VOID			Refresh(VOID);
	bool			NpcInRange(VOID);

	VOID			OnPaint(VOID);
	VOID			OnPaintTop(VOID);
	VOID			OnMove(RwInt32 nX, RwInt32 nY);
	VOID			OnMouseUp(const CKey& key);
	VOID			OnMouseMove(RwInt32 nFlags, RwInt32 nX, RwInt32 nY);
	VOID			OnMouseLeave(gui::CComponent* pComponent);
	VOID			OnClickFuse(gui::CComponent* pComponent);
	VOID			OnClickClose(gui::CComponent* pComponent);

	static CChipFusionGui*	m_pInstance;

	gui::CSlot			m_slotPaint;
	gui::CSlot			m_slotPaintTop;
	gui::CSlot			m_slotMove;
	gui::CSlot			m_slotMouseUp;
	gui::CSlot			m_slotMouseMove;
	gui::CSlot			m_slotMouseLeave;
	gui::CSlot			m_slotFuse;
	gui::CSlot			m_slotClose;

	gui::CPanel*		m_pTop;
	gui::CStaticBox*	m_pInfo;
	gui::CStaticBox*	m_pStatus;
	gui::CButton*		m_pBtnFuse;
	gui::CButton*		m_pBtnClose;

	CRegularSlotGui		m_slot[INPUTS];
	CRegularSlotGui		m_slotResult;

	SERIAL_HANDLE		m_hInput[INPUTS];
	int					m_aBagPos[INPUTS][2];	///< bag index / slot of the locked bag icon, -1 when none
	SERIAL_HANDLE		m_hNpc;
	bool				m_bConfirm;				///< first FUSE click asks for a second one
	bool				m_bWaiting;				///< request sent, waiting for GU_CHIP_FUSION_RES
	DWORD				m_dwStateTick;
	DWORD				m_dwStatusUntil;		///< a result / refusal stays shown until then
	int					m_nHoverSlot;
};

#endif
