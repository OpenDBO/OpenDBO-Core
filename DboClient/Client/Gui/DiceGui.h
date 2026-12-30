/******************************************************************************
* File			: DiceGui.h
* Author		: Hong SungBock
* Copyright		: (주)NTL
* Date			: 2008. 5. 26
* Abstract		: 
*****************************************************************************
* Desc			: 
*****************************************************************************/

#pragma once

// presetation
#include "NtlPLGui.h"

// shared
#include "NtlItem.h"

// dbo
#include "SlotGui.h"
#include "DiceManager.h"

class CDiceGui : public CNtlPLGui
{
public:
	CDiceGui(const RwChar* pName, RwUInt8 byWorkID)
	:CNtlPLGui(pName)
	,m_byWorkID(byWorkID)
	,m_byResultNum(0)
	,m_bGenerateResultEvent(false)
	,m_byFunctionFlag(dDICE_FUNCTION_NONE)
	{}

	virtual ~CDiceGui() {}

	virtual RwBool	Create(RwUInt8 byFunctionFlag) = 0;
	virtual VOID	Destroy() = 0;

	virtual RwBool	ReadyDice() = 0;

	RwUInt8			GetWorkID() { return m_byWorkID; }

	virtual VOID	SetResultNum(RwUInt8 byNum) { m_byResultNum = byNum; }
	virtual VOID	Switch(bool bOpen) = 0;

protected:
	CDiceGui() {}

protected:
	RwUInt8		m_byWorkID;
	RwUInt8		m_byResultNum;
	RwBool		m_bGenerateResultEvent;
	RwUInt8		m_byFunctionFlag;
};


class CActionDiceGui : public CDiceGui
{
public:
	CActionDiceGui(const RwChar* pName, RwUInt8 byWorkID)
	:CDiceGui(pName, byWorkID) {}
	virtual ~CActionDiceGui();

	RwBool		Create(RwUInt8 byFunctionFlag);
	VOID		Update(RwReal fElapsed);
	VOID		Destroy();

	VOID		Switch(bool bOpen);

	virtual RwBool	ReadyDice();
	virtual VOID	SetResultNum(RwUInt8 byNum);

	VOID			SetExplain(const WCHAR* pwcText);
	VOID			SetExplain2(const WCHAR* pwcText);

protected:
	CActionDiceGui() {}
	CActionDiceGui(const RwChar* pName) {}

	VOID			CheckInfoWindow();

	VOID			OnClicked_CloseButton(gui::CComponent* pComponent);
	VOID			OnMovieEnd(gui::CComponent* pComponent);
	VOID			OnFSCallback(const char* pcString, const char* pcString2);

protected:	
	gui::CSlot			m_slotCloseButton;
	gui::CSlot			m_slotFSCallback;
	gui::CSlot			m_slotMovieEnd;
	
	gui::CButton*		m_pExitButton;			///< 창닫기 버튼
	gui::CFlash*		m_pflashDice;			///< 주사위 플래쉬

	gui::CStaticBox*	m_pActionDiceExplain;	///< 액션 주사위 설명
	gui::CStaticBox*	m_pActionDiceExplain2;	///< 액션 주사위 설명2
	gui::CStaticBox*	m_pResultNum;			///< 주사위를 굴린 숫자
};


/// what a party member gets when the party rolls for a drop
struct sPARTY_DICE_ITEM
{
	RwBool			bEquiped;		///< FALSE : not for this class, race or gender, so no roll
	sITEM_PROFILE	itemProfile;	///< the handle is the one of the drop
};

/// roll, reserve or cancel for a drop of the party
class CItemDiceGui : public CDiceGui
{
public:
	CItemDiceGui(const RwChar* pName, RwUInt8 byWorkID);
	virtual ~CItemDiceGui();

	RwBool		Create(RwUInt8 byFunctionFlag);
	VOID		Update(RwReal fElapsed);
	VOID		Destroy();

	VOID		Switch(bool bOpen);

	virtual RwBool	ReadyDice();

	VOID			SetItemData(const sPARTY_DICE_ITEM& sItem);
	const sITEM_PROFILE& GetItemProfile() const { return m_sItem.itemProfile; }		///< stays after the window closes

protected:
	VOID			SendDice(RwUInt8 byDice);
	VOID			ShowRemainTime();
	VOID			CheckInfoWindow();

	VOID			OnClicked_BidButton(gui::CComponent* pComponent);
	VOID			OnClicked_ReserveButton(gui::CComponent* pComponent);
	VOID			OnClicked_CancelButton(gui::CComponent* pComponent);

	VOID			OnMove(RwInt32 iOldX, RwInt32 iOldY);
	VOID			OnMouseEnterSlot(gui::CComponent* pComponent);
	VOID			OnMouseLeaveSlot(gui::CComponent* pComponent);
	VOID			OnPaint();

protected:
	gui::CSlot			m_slotBid;
	gui::CSlot			m_slotReserve;
	gui::CSlot			m_slotCancel;
	gui::CSlot			m_slotMove;
	gui::CSlot			m_slotMouseEnter;
	gui::CSlot			m_slotMouseLeave;
	gui::CSlot			m_slotPaint;

	gui::CButton*		m_pbtnBid;
	gui::CButton*		m_pbtnReserve;
	gui::CButton*		m_pbtnCancel;
	gui::CProgressBar*	m_ppgbTime;
	gui::CProgressBar*	m_ppgbTimeImpend;		///< red one, for the last seconds
	gui::CPanel*		m_ppnlSlot;
	gui::CHtmlBox*		m_phbxTime;
	gui::CStaticBox*	m_pstbItemName;

	CRegularSlotGui		m_slot;

	RwReal				m_fRemain;				///< seconds left to choose
	RwInt32				m_iShownSecond;
	sPARTY_DICE_ITEM	m_sItem;
};
