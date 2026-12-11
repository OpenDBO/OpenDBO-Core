#include "precomp_dboclient.h"
#include "ChipFusionGui.h"

// core
#include "NtlDebug.h"

// shared
#include "NtlPacketGU.h"
#include "NtlResultCode.h"
#include "NtlMovement.h"
#include "ItemTable.h"

// presentation
#include "NtlPLGuiManager.h"

// sound
#include "GUISoundDefine.h"

// simulation
#include "NtlSLGlobal.h"
#include "NtlSLLogic.h"
#include "NtlSLApi.h"
#include "NtlSobManager.h"
#include "NtlSobAvatar.h"
#include "NtlSobItem.h"
#include "NtlSobItemAttr.h"
#include "NtlSLEventFunc.h"
#include "NtlWorldConcept.h"

// dbo
#include "DboGlobal.h"
#include "DboEvent.h"
#include "DboEventGenerator.h"
#include "DboLogic.h"
#include "DialogManager.h"
#include "AlarmManager.h"
#include "InfoWndManager.h"
#include "IconMoveManager.h"

namespace cf = chip_fusion_policy;

namespace
{
	// layout (pixels inside the window)
	const int WND_W = 300;
	const int WND_H = 214;
	const int TITLE_H = 26;
	const int PLATE = 40;
	const int ICON = 32;
	const int SLOT_Y = 46;
	const int SLOT_X[3] = { 22, 74, 126 };
	const int RESULT_X = 236;
	const int FUSE_W = 110;
	const int FUSE_H = 28;

	const COLORREF COL_TEXT = RGB(238, 238, 238);
	const COLORREF COL_GOOD = RGB(124, 232, 132);
	const COLORREF COL_BAD = RGB(255, 112, 100);
	const COLORREF COL_GOLD = RGB(255, 208, 74);

	const DWORD STATUS_HOLD_MS = 4000;
	const DWORD CONFIRM_MS = 4000;
	const DWORD WAIT_TIMEOUT_MS = 10000;

	CRectangle Rect(int x, int y, int w, int h) { CRectangle r; r.SetRectWH(x, y, w, h); return r; }

	gui::CSurface ColorSurface(int w, int h, COLORREF color, unsigned char alpha)
	{
		gui::CSurface s;
		s.m_Original.rtRect = Rect(0, 0, w, h);
		s.m_Original.uRed = GetRValue(color);
		s.m_Original.uGreen = GetGValue(color);
		s.m_Original.uBlue = GetBValue(color);
		s.m_Original.uAlpha = alpha;
		s.m_SnapShot = s.m_Original;
		return s;
	}

	gui::CPanel* Panel(gui::CComponent* parent, int x, int y, int w, int h, COLORREF col, unsigned char alpha)
	{
		gui::CPanel* p = NTL_NEW gui::CPanel(Rect(x, y, w, h), parent, GetNtlGuiManager()->GetSurfaceManager());
		p->AddSurface(ColorSurface(w, h, col, alpha));
		p->Enable(false);
		return p;
	}

	VOID Inset(gui::CComponent* parent, int x, int y, int w, int h, COLORREF line)
	{
		Panel(parent, x, y, w, h, line, 230);
		Panel(parent, x + 1, y + 1, w - 2, h - 2, RGB(7, 8, 14), 235);
	}

	gui::CStaticBox* Label(gui::CComponent* parent, int x, int y, int w, int h, DWORD style, COLORREF col, int fontSize, const WCHAR* text)
	{
		gui::CStaticBox* p = NTL_NEW gui::CStaticBox(Rect(x, y, w, h), parent, GetNtlGuiManager()->GetSurfaceManager(), style);
		p->CreateFontStd(DEFAULT_FONT, fontSize, DEFAULT_FONT_ATTR);
		p->SetTextColor(col);
		p->Enable(false);
		p->SetText(text);
		return p;
	}

	gui::CSurface CommonSurface(const char* name, int w, int h)
	{
		gui::CSurface s = GetNtlGuiManager()->GetSurfaceManager()->GetSurface("GameCommon.srf", name);
		if (w > 0 && h > 0)
		{
			s.m_Original.rtRect.SetRectWH(0, 0, w, h);
			s.m_SnapShot = s.m_Original;
		}
		return s;
	}

	VOID PlaySound(const char* file)
	{
		Logic_PlayGUISound(const_cast<char*>(file));
	}
}

CChipFusionGui* CChipFusionGui::m_pInstance = NULL;

CChipFusionGui::CChipFusionGui(const RwChar* pName)
	: CNtlPLGui(pName)
	, m_pTop(NULL), m_pInfo(NULL), m_pStatus(NULL), m_pBtnFuse(NULL), m_pBtnClose(NULL)
	, m_hNpc(INVALID_SERIAL_ID), m_bConfirm(false), m_bWaiting(false), m_dwStateTick(0), m_dwStatusUntil(0), m_nHoverSlot(-1)
{
	for (int i = 0; i < INPUTS; ++i)
	{
		m_hInput[i] = INVALID_SERIAL_ID;
		m_aBagPos[i][0] = m_aBagPos[i][1] = -1;
	}
}

CChipFusionGui::~CChipFusionGui(VOID)
{
}

RwBool CChipFusionGui::Create(VOID)
{
	NTL_FUNCTION("CChipFusionGui::Create");

	if (!CNtlPLGui::Create("", "", ""))
		NTL_RETURN(FALSE);

	m_pThis = NTL_NEW gui::CDialog(Rect(0, 0, WND_W, WND_H), GetNtlGuiManager()->GetGuiManager(), GetNtlGuiManager()->GetSurfaceManager());
	m_pThis->SetMovable(TRUE);
	m_pThis->SetFrameSize(Rect(0, 0, WND_W, TITLE_H));

	// frame, title bar and plates
	Panel(m_pThis, 0, 0, WND_W, WND_H, RGB(176, 140, 56), 240);
	Panel(m_pThis, 1, 1, WND_W - 2, WND_H - 2, RGB(18, 20, 30), 240);
	Panel(m_pThis, 1, 1, WND_W - 2, TITLE_H - 1, RGB(34, 30, 18), 240);
	Panel(m_pThis, 1, TITLE_H - 1, WND_W - 2, 1, RGB(200, 160, 60), 230);
	Label(m_pThis, 10, 0, 200, TITLE_H, COMP_TEXT_LEFT | COMP_TEXT_VERTICAL_CENTER, COL_GOLD, 110, L"Chip Fusion");

	for (int i = 0; i < INPUTS; ++i)
		Inset(m_pThis, SLOT_X[i], SLOT_Y, PLATE, PLATE, RGB(110, 170, 240));
	Label(m_pThis, SLOT_X[2] + PLATE, SLOT_Y, RESULT_X - SLOT_X[2] - PLATE, PLATE, COMP_TEXT_CENTER | COMP_TEXT_VERTICAL_CENTER, COL_TEXT, 110, L">>");
	Inset(m_pThis, RESULT_X, SLOT_Y, PLATE, PLATE, RGB(230, 190, 70));

	m_pInfo = Label(m_pThis, 10, SLOT_Y + PLATE + 10, WND_W - 20, 18, COMP_TEXT_CENTER | COMP_TEXT_VERTICAL_CENTER, COL_TEXT, 90, L"");
	m_pStatus = Label(m_pThis, 10, SLOT_Y + PLATE + 32, WND_W - 20, 36, COMP_TEXT_CENTER | COMP_TEXT_VERTICAL_CENTER, COL_TEXT, 90, L"");

	m_pBtnFuse = NTL_NEW gui::CButton(Rect((WND_W - FUSE_W) / 2, WND_H - FUSE_H - 14, FUSE_W, FUSE_H), m_pThis, GetNtlGuiManager()->GetSurfaceManager());
	m_pBtnFuse->AddSurfaceUp(CommonSurface("srfCommonBtnUp", FUSE_W, FUSE_H));
	m_pBtnFuse->AddSurfaceFocus(CommonSurface("srfCommonBtnFoc", FUSE_W, FUSE_H));
	m_pBtnFuse->AddSurfaceDown(CommonSurface("srfCommonBtnDown", FUSE_W, FUSE_H));
	m_pBtnFuse->AddSurfaceDisabled(CommonSurface("srfCommonBtnDown", FUSE_W, FUSE_H));
	m_pBtnFuse->SetTextFont(DEFAULT_FONT, 100, DEFAULT_FONT_ATTR);
	m_pBtnFuse->SetTextUpColor(RGB(255, 255, 255));
	m_pBtnFuse->SetTextFocusColor(RGB(255, 232, 150));
	m_pBtnFuse->SetTextDownColor(RGB(200, 200, 200));
	m_pBtnFuse->SetTextDisableColor(RGB(120, 120, 120));
	m_pBtnFuse->SetText(std::wstring(L"Fuse"));
	m_slotFuse = m_pBtnFuse->SigClicked().Connect(this, &CChipFusionGui::OnClickFuse);

	m_pBtnClose = NTL_NEW gui::CButton(Rect(WND_W - 21, 6, 14, 14), m_pThis, GetNtlGuiManager()->GetSurfaceManager());
	m_pBtnClose->AddSurfaceUp(CommonSurface("srfCloseBtnUp", 0, 0));
	m_pBtnClose->AddSurfaceFocus(CommonSurface("srfCloseBtnFoc", 0, 0));
	m_pBtnClose->AddSurfaceDown(CommonSurface("srfCloseBtnDown", 0, 0));
	m_pBtnClose->AddSurfaceDisabled(CommonSurface("srfCloseBtnDis", 0, 0));
	m_slotClose = m_pBtnClose->SigClicked().Connect(this, &CChipFusionGui::OnClickClose);

	const int iconOff = (PLATE - ICON) / 2;
	for (int i = 0; i < INPUTS; ++i)
	{
		m_slot[i].Create(m_pThis, DIALOG_CHIP_FUSION, REGULAR_SLOT_ITEM_SOB, SDS_NONE);
		m_slot[i].SetSize(ICON);
		m_slot[i].SetPosition_fromParent(SLOT_X[i] + iconOff, SLOT_Y + iconOff);
	}
	m_slotResult.Create(m_pThis, DIALOG_CHIP_FUSION, REGULAR_SLOT_ITEM_TABLE, SDS_NONE);
	m_slotResult.SetSize(ICON);
	m_slotResult.SetPosition_fromParent(RESULT_X + iconOff, SLOT_Y + iconOff);

	// the icons are drawn by a transparent panel above the plates
	m_pTop = Panel(m_pThis, 0, 0, WND_W, WND_H, RGB(0, 0, 0), 1);
	m_slotPaintTop = m_pTop->SigPaint().Connect(this, &CChipFusionGui::OnPaintTop);

	m_slotPaint = m_pThis->SigPaint().Connect(this, &CChipFusionGui::OnPaint);
	m_slotMove = m_pThis->SigMove().Connect(this, &CChipFusionGui::OnMove);
	m_slotMouseUp = m_pThis->SigMouseUp().Connect(this, &CChipFusionGui::OnMouseUp);
	m_slotMouseMove = m_pThis->SigMouseMove().Connect(this, &CChipFusionGui::OnMouseMove);
	m_slotMouseLeave = m_pThis->SigMouseLeave().Connect(this, &CChipFusionGui::OnMouseLeave);

	LinkMsg(g_EventNPCDialogOpen);
	LinkMsg(g_EventDialog);
	LinkMsg(g_EventWorldChange);

	m_pInstance = this;
	Show(false);

	NTL_RETURN(TRUE);
}

VOID CChipFusionGui::Destroy(VOID)
{
	NTL_FUNCTION("CChipFusionGui::Destroy");

	UnLinkMsg(g_EventNPCDialogOpen);
	UnLinkMsg(g_EventDialog);
	UnLinkMsg(g_EventWorldChange);

	if (m_pInstance == this)
		m_pInstance = NULL;

	for (int i = 0; i < INPUTS; ++i)
		m_slot[i].Destroy();
	m_slotResult.Destroy();

	if (m_pThis)
	{
		NTL_DELETE(m_pThis);
		m_pThis = NULL;
	}
	CNtlPLGui::Destroy();

	NTL_RETURNVOID();
}

RwInt32 CChipFusionGui::SwitchDialog(bool bOpen)
{
	if (bOpen)
	{
		PlaySound(GSD_SYSTEM_WINDOW_OPEN);
		m_pThis->SetPosition(GetDboGlobal()->GetScreenWidth() / 2 - WND_W / 2, GetDboGlobal()->GetScreenHeight() / 2 - WND_H / 2);
		OnMove(0, 0);
		ClearAll();
		m_bConfirm = false;
		m_bWaiting = false;
		m_dwStatusUntil = 0;
		m_nHoverSlot = -1;
		Refresh();
		GetDialogManager()->SwitchBag(TRUE);
	}
	else
	{
		// closing never consumes anything; a request already sent is still answered by the server
		PlaySound(GSD_SYSTEM_WINDOW_CLOSE);
		ClearAll();
		m_bConfirm = false;
		m_nHoverSlot = -1;
		GetInfoWndManager()->ShowInfoWindow(FALSE);
		Logic_CancelNpcFacing();
		m_hNpc = INVALID_SERIAL_ID;
	}

	Show(bOpen);
	return TRUE;
}

VOID CChipFusionGui::HandleEvents(RWS::CMsg& msg)
{
	if (msg.Id == g_EventNPCDialogOpen)
	{
		SDboNpcDialogOpen* pData = reinterpret_cast<SDboNpcDialogOpen*>(msg.pData);
		if (pData->eDialog != DIALOG_CHIP_FUSION || IsShow())
			return;

		m_hNpc = pData->hSerialId;
		if (!cf::Cfg().bEnabled || !GetDialogManager()->OpenDialog(DIALOG_CHIP_FUSION, pData->hSerialId))
		{
			m_hNpc = INVALID_SERIAL_ID;
			Logic_CancelNpcFacing();
			return;
		}
	}
	else if (msg.Id == g_EventDialog)
	{
		SDboEventDialog* pData = reinterpret_cast<SDboEventDialog*>(msg.pData);
		if (pData->iDestDialog != DIALOG_CHIP_FUSION)
			return;

		if (pData->iType == DIALOGEVENT_NPC_BYEBYE || pData->iType == DIALOGEVENT_OPEN_FAIL_NPC_DIALOG)
			GetDialogManager()->CloseDialog(DIALOG_CHIP_FUSION);
	}
	else if (msg.Id == g_EventWorldChange)
	{
		if (IsShow())
			GetDialogManager()->CloseDialog(DIALOG_CHIP_FUSION);
		else
			ClearAll();
		m_bWaiting = false;
	}
}

CNtlSobItem* CChipFusionGui::GetItem(SERIAL_HANDLE hItem)
{
	if (hItem == INVALID_SERIAL_ID)
		return NULL;
	CNtlSob* pSob = GetNtlSobManager()->GetSobObject(hItem);
	if (!pSob || pSob->GetClassID() != SLCLASS_SLOT_ITEM)
		return NULL;
	return reinterpret_cast<CNtlSobItem*>(pSob);
}

RwUInt32 CChipFusionGui::SlotChip(int nSlot)
{
	CNtlSobItem* pItem = GetItem(m_hInput[nSlot]);
	CNtlSobItemAttr* pAttr = pItem ? reinterpret_cast<CNtlSobItemAttr*>(pItem->GetSobAttr()) : NULL;
	sITEM_TBLDAT* pTbl = pAttr ? pAttr->GetItemTbl() : NULL;
	return pTbl ? pTbl->tblidx : cf::INVALID_CHIP;
}

int CChipFusionGui::HitSlot(int nX, int nY)
{
	for (int i = 0; i < INPUTS; ++i)
	{
		if (nX >= SLOT_X[i] && nX < SLOT_X[i] + PLATE && nY >= SLOT_Y && nY < SLOT_Y + PLATE)
			return i;
	}
	return -1;
}

bool CChipFusionGui::NpcInRange(VOID)
{
	CNtlSobAvatar* pAvatar = GetNtlSLGlobal()->GetSobAvatar();
	CNtlSob* pNpc = m_hNpc != INVALID_SERIAL_ID ? GetNtlSobManager()->GetSobObject(m_hNpc) : NULL;
	if (!pAvatar || !pNpc)
		return false;
	return Logic_InFollowRange(pAvatar, reinterpret_cast<CNtlSobActor*>(pNpc), DBO_DISTANCE_CHECK_TOLERANCE) != FALSE;
}

VOID CChipFusionGui::SetStatus(const WCHAR* text, COLORREF col)
{
	m_pStatus->SetTextColor(col);
	m_pStatus->SetText(text ? text : L"");
	m_dwStatusUntil = GetTickCount() + STATUS_HOLD_MS;
}

// the bag icon of a chip in the window stays disabled while a slot references it
VOID CChipFusionGui::LockBagIcon(int nSlot, CNtlSobItem* pItem, bool bLock)
{
	int* pPos = m_aBagPos[nSlot];
	if (bLock)
	{
		if (pItem && pItem->GetItemPosition() == CNtlSobItem::SIP_BAG_CHILD)
		{
			pPos[0] = (int)pItem->GetParentItemSlotIdx();
			pPos[1] = pItem->GetItemSlotIdx();
			CDboEventGenerator::EnableItemIcon(FALSE, PLACE_BAG, pPos[1], pPos[0]);
		}
	}
	else if (pPos[0] >= 0)
	{
		bool bStillUsed = false;
		for (int i = 0; i < INPUTS; ++i)
		{
			if (i != nSlot && m_aBagPos[i][0] == pPos[0] && m_aBagPos[i][1] == pPos[1])
				bStillUsed = true;
		}
		if (!bStillUsed)
			CDboEventGenerator::EnableItemIcon(TRUE, PLACE_BAG, pPos[1], pPos[0]);
		pPos[0] = pPos[1] = -1;
	}
}

VOID CChipFusionGui::ClearSlot(int nSlot)
{
	if (nSlot < 0 || nSlot >= INPUTS)
		return;
	LockBagIcon(nSlot, NULL, false);
	m_hInput[nSlot] = INVALID_SERIAL_ID;
	m_slot[nSlot].Clear();
}

VOID CChipFusionGui::ClearAll(VOID)
{
	for (int i = 0; i < INPUTS; ++i)
		ClearSlot(i);
	m_slotResult.Clear();
}

bool CChipFusionGui::TrySelect(int nSlot, SERIAL_HANDLE hItem)
{
	const cf::Config& cfg = cf::Cfg();
	CNtlSobItem* pItem = GetItem(hItem);
	CNtlSobItemAttr* pAttr = pItem ? reinterpret_cast<CNtlSobItemAttr*>(pItem->GetSobAttr()) : NULL;
	sITEM_TBLDAT* pTbl = pAttr ? pAttr->GetItemTbl() : NULL;
	if (!pTbl || !cf::IsFusionChip(cfg, pTbl->tblidx))
	{
		SetStatus(cf::ReasonText(cf::REASON_INVALID_CHIP), COL_BAD);
		PlaySound(GSD_SYSTEM_WARNING_NOTIFY);
		return false;
	}
	if (cf::Level(cfg, pTbl->tblidx) >= (int)cfg.levelCount)
	{
		SetStatus(cf::ReasonText(cf::REASON_MAX_LEVEL), COL_BAD);
		PlaySound(GSD_SYSTEM_WARNING_NOTIFY);
		return false;
	}
	if (pItem->GetItemPosition() != CNtlSobItem::SIP_BAG_CHILD)
	{
		SetStatus(cf::ReasonText(cf::REASON_ITEM_LOCKED), COL_BAD);
		return false;
	}

	// one stack can fill several slots while it holds enough chips
	int uses = 0;
	for (int i = 0; i < INPUTS; ++i)
	{
		if (i != nSlot && m_hInput[i] == hItem)
			++uses;
	}
	if (uses + 1 > (int)pAttr->GetStackNum())
	{
		SetStatus(cf::ReasonText(cf::REASON_STACK_TOO_SMALL), COL_BAD);
		return false;
	}

	ClearSlot(nSlot);
	m_hInput[nSlot] = hItem;
	m_slot[nSlot].SetIcon(hItem);
	LockBagIcon(nSlot, pItem, true);
	m_bConfirm = false;
	m_dwStatusUntil = 0;
	PlaySound(GSD_SYSTEM_ICON_SET);
	Refresh();
	return true;
}

bool CChipFusionGui::AutoPlace(SERIAL_HANDLE hItem)
{
	if (m_bWaiting)
		return true;
	if (!GetItem(hItem))
		return false;
	for (int i = 0; i < INPUTS; ++i)
	{
		if (m_hInput[i] == INVALID_SERIAL_ID)
		{
			TrySelect(i, hItem);
			return true;
		}
	}
	SetStatus(L"The 3 slots are full. Click a slot to take a chip out.", COL_BAD);
	PlaySound(GSD_SYSTEM_WARNING_NOTIFY);
	return true;
}

VOID CChipFusionGui::Refresh(VOID)
{
	const cf::Config& cfg = cf::Cfg();
	std::uint32_t ids[INPUTS];
	int loaded = 0;
	for (int i = 0; i < INPUTS; ++i)
	{
		ids[i] = SlotChip(i);
		if (ids[i] != cf::INVALID_CHIP)
			++loaded;
	}

	const bool bFull = loaded == INPUTS;
	const cf::Reason check = bFull ? cf::ValidateInputs(cfg, ids) : cf::REASON_INVALID_CHIP;
	const bool bValid = bFull && check == cf::REASON_FUSED;
	const RwUInt32 cost = bValid ? cf::CostForTarget(cfg, cf::Level(cfg, ids[0]) + 1) : 0;
	const bool bZeni = bValid && Logic_GetZenny() >= cost;

	m_slotResult.Clear();
	WCHAR info[128];
	if (bValid)
	{
		const std::uint32_t result = cfg.bRequireSameFamily ? cf::ResultChip(cfg, ids, 0) : cf::INVALID_CHIP;
		if (result != cf::INVALID_CHIP)
			m_slotResult.SetIcon(REGULAR_SLOT_ITEM_TABLE, result);
		swprintf_s(info, 128, L"Cost: %s Zeni    Success: %d%%", Logic_FormatZeni(cost), cfg.nSuccessPercent);
	}
	else
		swprintf_s(info, 128, L"Chips: %d/%d    Success: %d%%", loaded, (int)INPUTS, cfg.nSuccessPercent);
	m_pInfo->SetText(info);

	if (m_dwStatusUntil == 0 || GetTickCount() >= m_dwStatusUntil)
	{
		m_dwStatusUntil = 0;
		const WCHAR* text = L"Put 3 chips of the same level here.";
		COLORREF col = COL_TEXT;
		if (m_bWaiting)
			text = L"Fusing...";
		else if (bFull && !bValid)
		{
			text = cf::ReasonText(check);
			col = COL_BAD;
		}
		else if (bValid && !bZeni)
		{
			text = cf::ReasonText(cf::REASON_NO_ZENI);
			col = COL_BAD;
		}
		else if (bValid && m_bConfirm)
		{
			text = L"Press Fuse again to confirm.";
			col = COL_GOLD;
		}
		else if (bValid)
		{
			text = L"Ready. Press Fuse.";
			col = COL_GOOD;
		}
		m_pStatus->SetTextColor(col);
		m_pStatus->SetText(text);
	}

	m_pBtnFuse->ClickEnable(bValid && bZeni && !m_bWaiting);
}

VOID CChipFusionGui::OnPaint(VOID)
{
	// chips that left the bag (moved, sold, consumed) leave their slot
	bool bChanged = false;
	for (int i = 0; i < INPUTS; ++i)
	{
		if (m_hInput[i] != INVALID_SERIAL_ID && !GetItem(m_hInput[i]))
		{
			ClearSlot(i);
			bChanged = true;
		}
	}

	const DWORD now = GetTickCount();
	if (m_bWaiting && now - m_dwStateTick > WAIT_TIMEOUT_MS)
	{
		m_bWaiting = false;
		bChanged = true;
	}
	if (m_bConfirm && now - m_dwStateTick > CONFIRM_MS)
	{
		m_bConfirm = false;
		bChanged = true;
	}
	if (m_dwStatusUntil != 0 && now >= m_dwStatusUntil)
		bChanged = true;
	if (bChanged)
		Refresh();

	// walking away from the merchant closes the window (the server checks the distance again)
	if (!m_bWaiting && m_hNpc != INVALID_SERIAL_ID && !NpcInRange())
		GetDialogManager()->CloseDialog(DIALOG_CHIP_FUSION);
}

VOID CChipFusionGui::OnPaintTop(VOID)
{
	for (int i = 0; i < INPUTS; ++i)
		m_slot[i].Paint();
	m_slotResult.Paint();
}

VOID CChipFusionGui::OnMove(RwInt32 nX, RwInt32 nY)
{
	CRectangle rect = m_pThis->GetScreenRect();
	for (int i = 0; i < INPUTS; ++i)
		m_slot[i].SetParentPosition(rect.left, rect.top);
	m_slotResult.SetParentPosition(rect.left, rect.top);
}

VOID CChipFusionGui::OnMouseUp(const CKey& key)
{
	const int nSlot = HitSlot((int)key.m_fX, (int)key.m_fY);
	if (nSlot < 0 || m_bWaiting)
		return;

	if (key.m_nID == UD_LEFT_BUTTON && GetIconMoveManager()->IsActive())
	{
		// a chip carried from the bag
		if (GetIconMoveManager()->GetSrcPlace() != PLACE_BAG || GetIconMoveManager()->GetSrcSerial() == INVALID_SERIAL_ID)
			return;
		if (TrySelect(nSlot, GetIconMoveManager()->GetSrcSerial()))
			GetIconMoveManager()->IconMoveEnd();
		return;
	}

	if ((key.m_nID == UD_LEFT_BUTTON || key.m_nID == UD_RIGHT_BUTTON) && !GetIconMoveManager()->IsActive() && m_hInput[nSlot] != INVALID_SERIAL_ID)
	{
		// a click takes the chip out again (it never left the bag)
		ClearSlot(nSlot);
		m_bConfirm = false;
		m_dwStatusUntil = 0;
		m_nHoverSlot = -1;
		GetInfoWndManager()->ShowInfoWindow(FALSE);
		Refresh();
	}
}

VOID CChipFusionGui::OnMouseMove(RwInt32 nFlags, RwInt32 nX, RwInt32 nY)
{
	const int hit = HitSlot(nX, nY);
	const int slot = (hit >= 0 && GetItem(m_hInput[hit])) ? hit : -1;
	if (slot == m_nHoverSlot)
		return;
	m_nHoverSlot = slot;
	if (slot < 0)
	{
		GetInfoWndManager()->ShowInfoWindow(FALSE);
		return;
	}
	CRectangle rect = m_pThis->GetScreenRect();
	GetInfoWndManager()->ShowInfoWindow(TRUE, CInfoWndManager::INFOWND_ITEM, rect.left + SLOT_X[slot], rect.top + SLOT_Y, GetItem(m_hInput[slot]), DIALOG_CHIP_FUSION);
}

VOID CChipFusionGui::OnMouseLeave(gui::CComponent* pComponent)
{
	if (m_nHoverSlot >= 0)
	{
		m_nHoverSlot = -1;
		GetInfoWndManager()->ShowInfoWindow(FALSE);
	}
}

VOID CChipFusionGui::OnClickFuse(gui::CComponent* pComponent)
{
	if (m_bWaiting || !NpcInRange())
		return;

	if (!m_bConfirm)
	{
		m_bConfirm = true;
		m_dwStateTick = GetTickCount();
		m_dwStatusUntil = 0;
		Refresh();
		return;
	}

	RwUInt8 abyPlace[INPUTS], abyPos[INPUTS];
	for (int i = 0; i < INPUTS; ++i)
	{
		abyPlace[i] = INVALID_BYTE;
		abyPos[i] = INVALID_BYTE;
		if (!Logic_GetItemContainerPosFromHandle(m_hInput[i], abyPlace[i], abyPos[i]))
		{
			m_bConfirm = false;
			SetStatus(cf::ReasonText(cf::REASON_ITEM_LOCKED), COL_BAD);
			Refresh();
			return;
		}
	}

	m_bConfirm = false;
	m_bWaiting = true;
	m_dwStateTick = GetTickCount();
	m_dwStatusUntil = 0;
	GetDboGlobal()->GetGamePacketGenerator()->SendChipFusionReq(m_hNpc, abyPlace, abyPos);
	Refresh();
}

VOID CChipFusionGui::OnClickClose(gui::CComponent* pComponent)
{
	GetDialogManager()->CloseDialog(DIALOG_CHIP_FUSION);
}

VOID CChipFusionGui::OnResult(const sGU_CHIP_FUSION_RES* pRes)
{
	if (!pRes)
		return;

	m_bWaiting = false;
	m_bConfirm = false;
	const bool bProcessed = pRes->wResultCode == GAME_SUCCESS;
	if (bProcessed)
		ClearAll();		// consumed chips disappear anyway; chips that survived a failure are released

	COLORREF col = COL_BAD;
	if (bProcessed && pRes->byReason == cf::REASON_FUSED)
	{
		col = COL_GOOD;
		if (pRes->resultTblidx != INVALID_TBLIDX)
			m_slotResult.SetIcon(REGULAR_SLOT_ITEM_TABLE, pRes->resultTblidx);
		PlaySound(GSD_SYSTEM_ITEM_LIGHT_ON);
	}
	else
		PlaySound(GSD_SYSTEM_WARNING_NOTIFY);

	Refresh();
	if (bProcessed && pRes->byReason == cf::REASON_FUSED && pRes->resultTblidx != INVALID_TBLIDX)
		m_slotResult.SetIcon(REGULAR_SLOT_ITEM_TABLE, pRes->resultTblidx);	// keep the new chip on show
	SetStatus(cf::ReasonText(pRes->byReason), col);
}
