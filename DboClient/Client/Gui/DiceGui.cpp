#include "precomp_dboclient.h"
#include "DiceGui.h"

// core
#include "NtlDebug.h"
#include "NtlMath.h"

// shared
#include "ItemTable.h"
#include "NtlParty.h"
#include "TextAllTable.h"
#include "TableContainer.h"

// presentation
#include "NtlPLGuiManager.h"

// dbo
#include "InfoWndManager.h"
#include "DiceManager.h"
#include "DialogManager.h"
#include "AlarmManager.h"
#include "DisplayStringManager.h"
#include "DboEventGenerator.h"
#include "DboGlobal.h"
#include "DboLogic.h"


#define dDICE_FLASH_NAME		"Dice_play.swf"
#define dDICE_LIMIT_TIME		((RwReal)(DBO_MAX_TIME_PARTY_DICE_ITEM/1000))
#define dDICE_IMPEND_TIME		10.f		///< seconds left when the time bar turns red


//////////////////////////////////////////////////////////////////////////
//	CActionDiceGui
//////////////////////////////////////////////////////////////////////////

CActionDiceGui::~CActionDiceGui()
{

}

RwBool CActionDiceGui::Create(RwUInt8 byFunctionFlag)
{
	NTL_FUNCTION( "CActionDiceGui::Create" );

	if(!CNtlPLGui::Create("", "gui\\Dice.srf", "gui\\ActionDice.frm"))
		NTL_RETURN(FALSE);

	CNtlPLGui::CreateComponents(CNtlPLGuiManager::GetInstance()->GetGuiManager());

	m_pThis = (gui::CDialog*)GetComponent("dlgMain");

	// 창닫기 버튼
	m_pExitButton = (gui::CButton*)GetComponent( "btnExit" );
	m_slotCloseButton = m_pExitButton->SigClicked().Connect(this, &CActionDiceGui::OnClicked_CloseButton);

	// 주사위 플래쉬
	m_pflashDice = (gui::CFlash*)GetComponent("flaDice");
	m_slotMovieEnd = m_pflashDice->SigMovieEnd().Connect( this, &CActionDiceGui::OnMovieEnd );
	m_slotFSCallback = m_pflashDice->SigFSCallBack().Connect( this, &CActionDiceGui::OnFSCallback );

	// 액션 주사위 설명
	m_pActionDiceExplain = (gui::CStaticBox*)GetComponent("stbActionDiceExplain");	

	// 액션 주사위 설명2
	m_pActionDiceExplain2 = (gui::CStaticBox*)GetComponent("stbActionDiceExplain2");
	m_pActionDiceExplain2->SetTextColor( RGB(255, 192, 0) );

	// 주사위를 굴린 숫자
	m_pResultNum = (gui::CStaticBox*)GetComponent("stbResultNum");
	m_pResultNum->CreateFontStd(DEFAULT_FONT, 300, DEFAULT_FONT_ATTR);

	// default value
	m_byFunctionFlag = byFunctionFlag;

	if( BIT_FLAG_TEST(m_byFunctionFlag, dDICE_FUNCTION_DISABLE_CLOSE_BUTTON) )
		m_pExitButton->ClickEnable(false);

	if( BIT_FLAG_TEST(m_byFunctionFlag, dDICE_FUNCTION_DISABLE_CLICK_DICE) )
		m_pflashDice->Enable(false);

	Show(false);

	NTL_RETURN(TRUE);
}

VOID CActionDiceGui::Destroy()
{
	NTL_FUNCTION("CActionDiceGui::Destroy");

	CheckInfoWindow();
	GetNtlGuiManager()->RemoveUpdateFuncWithoutRefCheck( this );

	m_pflashDice->Unload();

	CNtlPLGui::DestroyComponents();
	CNtlPLGui::Destroy(); 

	NTL_RETURNVOID();
}

VOID CActionDiceGui::Update(RwReal fElapsed)
{
	if( IsShow() == FALSE )
		return;

	m_pflashDice->Update(fElapsed);
}

RwBool CActionDiceGui::ReadyDice()
{
	if( m_bGenerateResultEvent )
		return FALSE;

	if( m_pflashDice->Load(dDICE_FLASH_NAME) == false )
	{
		DBO_FAIL("Not eixst dice flash file : " << dDICE_FLASH_NAME );		
		return FALSE;
	}

	CRectangle rtFlash = m_pflashDice->GetFrameResolution();

	m_pflashDice->SetSize(rtFlash.GetWidth(), rtFlash.GetHeight());

	return TRUE;
}

VOID CActionDiceGui::SetResultNum(RwUInt8 byNum)
{
	m_byResultNum = byNum;

	if( BIT_FLAG_TEST(m_byFunctionFlag, dDICE_FUNCTION_DISABLE_CLICK_DICE) )
	{
		m_pflashDice->Invoke("gotoAndPlay", "%s", "click");
	}
	else
	{
		m_pflashDice->Invoke("gotoAndPlay", "%s", "play");
	}	
}

VOID CActionDiceGui::SetExplain(const WCHAR* pwcText)
{
	m_pActionDiceExplain->SetText(pwcText);
}

VOID CActionDiceGui::SetExplain2(const WCHAR* pwcText)
{
	m_pActionDiceExplain2->SetText(pwcText);
}

VOID CActionDiceGui::CheckInfoWindow()
{
	if( GetInfoWndManager()->GetRequestGui() == DIALOG_DICE_MANAGER )
		GetInfoWndManager()->ShowInfoWindow( FALSE );
}

VOID CActionDiceGui::OnClicked_CloseButton(gui::CComponent* pComponent)
{
	Switch(false);
	GetDiceManager()->LineUpDice();
}

VOID CActionDiceGui::OnMovieEnd(gui::CComponent* pComponent)
{
	// 주사위가 돌아가다가 멈추었을 때
	m_pResultNum->SetText(m_byResultNum);

	// 다시 주사위를 돌리기 위한 초기화
	ReadyDice();

	if( false == BIT_FLAG_TEST(m_byFunctionFlag, dDICE_FUNCTION_DISABLE_CLICK_DICE) )
	{
		m_pflashDice->Enable(true);
		m_pflashDice->RestartMovie();
	}

	m_bGenerateResultEvent = FALSE;
	CDboEventGenerator::DiceResultShow(Logic_GetAvatarHandle(), m_byWorkID, m_byResultNum);
}

VOID CActionDiceGui::OnFSCallback(const char* pcString, const char* pcString2)
{
	if( !pcString )
		return;

	// 주사위를 클릭했을 때
	CDboEventGenerator::DiceRequestResulttoServer(m_byWorkID);	

	m_pResultNum->Clear();
	m_pflashDice->Enable(false);
	m_bGenerateResultEvent = TRUE;
}

VOID CActionDiceGui::Switch(bool bOpen)
{
	if( bOpen )
	{
		Show(true);
		GetNtlGuiManager()->AddUpdateFunc( this );
	}
	else
	{
		if( m_bGenerateResultEvent )
		{
			// 주사위 플래쉬 애니메이션이 끝나 결과를 보여주기 전에 주사위 GUI를 닫았다
			// 주사위 GUI 외에 주사위 결과를 보여주는 곳(채팅, 말풍선 등)을 위해 이벤트를 보낸다
			CDboEventGenerator::DiceResultShow(Logic_GetAvatarHandle(), m_byWorkID, m_byResultNum);
		}

		CheckInfoWindow();

		Show(false);
		GetNtlGuiManager()->RemoveUpdateFuncWithoutRefCheck( this );

		if( false == BIT_FLAG_TEST(m_byFunctionFlag, dDICE_FUNCTION_DISABLE_CLICK_DICE) )
			m_pflashDice->Enable(true);

		m_pResultNum->Clear();
		m_pflashDice->Unload();
		m_byResultNum			= 0;
		m_bGenerateResultEvent	= FALSE;
	}
}


//////////////////////////////////////////////////////////////////////////
//	CItemDiceGui
//////////////////////////////////////////////////////////////////////////

CItemDiceGui::CItemDiceGui(const RwChar* pName, RwUInt8 byWorkID)
:CDiceGui(pName, byWorkID)
,m_pbtnBid(NULL)
,m_pbtnReserve(NULL)
,m_pbtnCancel(NULL)
,m_ppgbTime(NULL)
,m_ppgbTimeImpend(NULL)
,m_ppnlSlot(NULL)
,m_phbxTime(NULL)
,m_pstbItemName(NULL)
,m_fRemain(0.f)
,m_iShownSecond(-1)
,m_sItem()
{
}

CItemDiceGui::~CItemDiceGui()
{
}

RwBool CItemDiceGui::Create(RwUInt8 byFunctionFlag)
{
	NTL_FUNCTION( "CItemDiceGui::Create" );

	if(!CNtlPLGui::Create("gui\\ItemDivideDiceGui.rsr", "gui\\ItemDivideDiceGui.srf", "gui\\ItemDivideDiceGui.frm"))
		NTL_RETURN(FALSE);

	CNtlPLGui::CreateComponents(CNtlPLGuiManager::GetInstance()->GetGuiManager());

	m_byFunctionFlag = byFunctionFlag;

	m_pThis				= (gui::CDialog*)GetComponent("dlgMain");
	m_pbtnBid			= (gui::CButton*)GetComponent("btnBid");
	m_pbtnReserve		= (gui::CButton*)GetComponent("btnFare");
	m_pbtnCancel		= (gui::CButton*)GetComponent("btnCancel");
	m_ppgbTime			= (gui::CProgressBar*)GetComponent("pgbLimitTime");
	m_ppgbTimeImpend	= (gui::CProgressBar*)GetComponent("pgbLimitTimeImpend");
	m_ppnlSlot			= (gui::CPanel*)GetComponent("pnlSlotItemBack");
	m_phbxTime			= (gui::CHtmlBox*)GetComponent("hbxLimitTimeHtml");

	m_pbtnBid->SetTextDisableColor(RGB(128, 128, 128));
	m_pbtnBid->SetText(GetDisplayStringManager()->GetString("DST_ITEM_DIVISION_DICE_BID"));
	m_pbtnReserve->SetText(GetDisplayStringManager()->GetString("DST_ITEM_DIVISION_DICE_FARE"));
	m_pbtnReserve->SetToolTip(std::wstring(GetDisplayStringManager()->GetString("DST_ITEM_DIVISION_DICE_FARE_TOOLTIP")));
	m_pbtnCancel->SetText(GetDisplayStringManager()->GetString("DST_ITEM_DIVISION_DICE_CANCEL"));
	m_pbtnCancel->SetToolTip(std::wstring(GetDisplayStringManager()->GetString("DST_ITEM_DIVISION_DICE_CANCEL_TOOLTIP")));

	// the background has a box for the item name, the layout has no text for it
	CRectangle rect;
	rect.SetRect(76, 23, 226, 47);
	m_pstbItemName = NTL_NEW gui::CStaticBox(rect, m_pThis, GetNtlGuiManager()->GetSurfaceManager());
	m_pstbItemName->CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR);
	m_pstbItemName->SetTextStyle(COMP_TEXT_CENTER);
	m_pstbItemName->Enable(false);

	m_slot.Create(m_pThis, DIALOG_DICE_MANAGER, REGULAR_SLOT_ITEM_TABLE);
	m_slot.SetPosition_fromParent(27, 19);

	m_slotBid			= m_pbtnBid->SigClicked().Connect( this, &CItemDiceGui::OnClicked_BidButton );
	m_slotReserve		= m_pbtnReserve->SigClicked().Connect( this, &CItemDiceGui::OnClicked_ReserveButton );
	m_slotCancel		= m_pbtnCancel->SigClicked().Connect( this, &CItemDiceGui::OnClicked_CancelButton );
	m_slotMove			= m_pThis->SigMove().Connect( this, &CItemDiceGui::OnMove );
	m_slotPaint			= m_pThis->SigPaint().Connect( this, &CItemDiceGui::OnPaint );
	m_slotMouseEnter	= m_ppnlSlot->SigMouseEnter().Connect( this, &CItemDiceGui::OnMouseEnterSlot );
	m_slotMouseLeave	= m_ppnlSlot->SigMouseLeave().Connect( this, &CItemDiceGui::OnMouseLeaveSlot );

	Show(false);

	NTL_RETURN(TRUE);
}

VOID CItemDiceGui::Destroy()
{
	NTL_FUNCTION("CItemDiceGui::Destroy");

	CheckInfoWindow();

	GetNtlGuiManager()->RemoveUpdateFuncWithoutRefCheck( this );

	m_slot.Destroy();

	CNtlPLGui::DestroyComponents();
	CNtlPLGui::Destroy();

	NTL_RETURNVOID();
}

VOID CItemDiceGui::Update(RwReal fElapsed)
{
	if( !IsShow() )
		return;

	m_fRemain -= fElapsed;
	if( m_fRemain <= 0.f )
	{
		// the server counts whoever did not answer as cancelled
		GetDiceManager()->Close(m_byWorkID);
		return;
	}

	ShowRemainTime();
}

VOID CItemDiceGui::ShowRemainTime()
{
	bool bImpend = m_fRemain <= dDICE_IMPEND_TIME;
	gui::CProgressBar* pBar = bImpend ? m_ppgbTimeImpend : m_ppgbTime;

	m_ppgbTime->Show(!bImpend);
	m_ppgbTimeImpend->Show(bImpend);

	RwInt32 iMin, iMax;
	pBar->GetRange(iMin, iMax);
	pBar->SetPos((RwInt32)(iMax * m_fRemain / dDICE_LIMIT_TIME));

	RwInt32 iSecond = (RwInt32)ceilf(m_fRemain);
	if( iSecond == m_iShownSecond )
		return;

	m_iShownSecond = iSecond;

	WCHAR awcText[256];
	RwInt32 iLength = swprintf_s(awcText, GetDisplayStringManager()->GetString("DST_ITEM_DIVISION_DICE_LIMIT_TIME"), iSecond);

	m_phbxTime->Clear();
	m_phbxTime->SetHtmlFromMemory(awcText, iLength);
}

RwBool CItemDiceGui::ReadyDice()
{
	m_fRemain = dDICE_LIMIT_TIME;
	m_iShownSecond = -1;

	return TRUE;
}

VOID CItemDiceGui::SetItemData(const sPARTY_DICE_ITEM& sItem)
{
	m_sItem = sItem;

	const sITEM_PROFILE& sProfile = m_sItem.itemProfile;

	m_slot.Clear();
	m_slot.SetSerialType(sProfile.bNeedToIdentify ? REGULAR_SLOT_ITEM_NOT_IDENTIFICATION : REGULAR_SLOT_ITEM_TABLE);
	m_slot.SetIcon(sProfile.tblidx);

	sITEM_TBLDAT* pITEM_TBLDAT = Logic_GetItemDataFromTable(sProfile.tblidx);
	if( sProfile.bNeedToIdentify || !pITEM_TBLDAT )
	{
		m_pstbItemName->SetTextColor(RGB(255, 255, 255));
		m_pstbItemName->SetText(sProfile.bNeedToIdentify ? GetDisplayStringManager()->GetString("DST_ITEM_UNIDENTIFIED") : L"");
	}
	else
	{
		m_pstbItemName->SetTextColor(Logic_GetItemRankColor(sProfile.byRank));
		m_pstbItemName->SetText(API_GetTableContainer()->GetTextAllTable()->GetItemTbl()->GetText(pITEM_TBLDAT->Name).c_str());
	}

	m_pbtnBid->ClickEnable(m_sItem.bEquiped);
	m_pbtnBid->SetToolTip(std::wstring(GetDisplayStringManager()->GetString(m_sItem.bEquiped ? "DST_ITEM_DIVISION_DICE_BID_TOOLTIP" : "DST_ITEM_DIVISION_DICE_BID_TOOLTIP_CANNOT_BID")));

	ShowRemainTime();
}

VOID CItemDiceGui::SendDice(RwUInt8 byDice)
{
	// the window closes when the server answers
	GetDboGlobal()->GetGamePacketGenerator()->SendItemDiceReq(m_sItem.itemProfile.handle, byDice);
}

VOID CItemDiceGui::CheckInfoWindow()
{
	if( GetInfoWndManager()->GetRequestGui() == DIALOG_DICE_MANAGER )
		GetInfoWndManager()->ShowInfoWindow( FALSE );
}

VOID CItemDiceGui::OnClicked_BidButton(gui::CComponent* pComponent)
{
	SendDice(DBO_ITEM_DICE_DICE);
}

VOID CItemDiceGui::OnClicked_ReserveButton(gui::CComponent* pComponent)
{
	SendDice(DBO_ITEM_DICE_RESERVE);
}

VOID CItemDiceGui::OnClicked_CancelButton(gui::CComponent* pComponent)
{
	SendDice(DBO_ITEM_DICE_CANCELED);
}

VOID CItemDiceGui::OnMove(RwInt32 iOldX, RwInt32 iOldY)
{
	CRectangle rtScreen = m_pThis->GetScreenRect();

	m_slot.SetParentPosition(rtScreen.left, rtScreen.top);

	CheckInfoWindow();
}

VOID CItemDiceGui::OnMouseEnterSlot(gui::CComponent* pComponent)
{
	if( m_slot.GetSerial() == INVALID_SERIAL_ID )
		return;

	CRectangle rtScreen = m_pThis->GetScreenRect();
	bool bUnidentified = m_slot.GetSerialType() == REGULAR_SLOT_ITEM_NOT_IDENTIFICATION;

	GetInfoWndManager()->ShowInfoWindow(TRUE, bUnidentified ? CInfoWndManager::INFOWND_UNIDENTIFIED_ITEM : CInfoWndManager::INFOWND_PROFILE_ITEM,
										rtScreen.left + m_slot.GetX_fromParent(),
										rtScreen.top + m_slot.GetY_fromParent(),
										bUnidentified ? NULL : &m_sItem.itemProfile, DIALOG_DICE_MANAGER );
}

VOID CItemDiceGui::OnMouseLeaveSlot(gui::CComponent* pComponent)
{
	CheckInfoWindow();
}

VOID CItemDiceGui::OnPaint()
{
	if( m_slot.GetSerial() != INVALID_SERIAL_ID )
		m_slot.Paint();
}

VOID CItemDiceGui::Switch(bool bOpen)
{
	Show(bOpen);

	if( bOpen )
	{
		GetNtlGuiManager()->AddUpdateFunc( this );
	}
	else
	{
		CheckInfoWindow();
		GetNtlGuiManager()->RemoveUpdateFuncWithoutRefCheck( this );
		m_slot.Clear();
	}
}
