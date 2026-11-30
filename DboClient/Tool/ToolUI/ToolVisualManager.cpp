#include "stdafx.h"
#include "ToolVisualManager.h"
#include "UITheme.h"

IMPLEMENT_DYNCREATE(CToolVisualManager, CMFCVisualManagerOfficeXP)

static const COLORREF WHITE = RGB(255, 255, 255);

/// the global data keeps these as HBRUSH of the system colors: they outlive the manager
static CBrush s_brShadow;
static CBrush s_brHilite;
static CBrush s_brWindow;

static void ResetBrush(CBrush& brush, COLORREF clr)
{
    brush.DeleteObject();
    brush.CreateSolidBrush(clr);
}

static void ResetPen(CPen& pen, COLORREF clr)
{
    pen.DeleteObject();
    pen.CreatePen(PS_SOLID, 1, clr);
}

CToolVisualManager::CToolVisualManager()
{
    // the constructor of the base already took the colors from Windows
    OnUpdateSystemColors();
}

void CToolVisualManager::SetGlobalColors()
{
    // in the light look the Windows colors stay: the panes and their controls use them too
    if(!UITheme::IsDark())
        return;

    const UITheme::SPalette& pal = UITheme::GetPalette();
    AFX_GLOBAL_DATA* pData = GetGlobalData();

    pData->clrBarFace = pData->clrBtnFace = pal.clrBar;
    pData->clrBarShadow = pData->clrBtnShadow = pal.clrBorder;
    pData->clrBarDkShadow = pData->clrBtnDkShadow = RGB(20, 20, 20);
    pData->clrBarLight = pData->clrBtnLight = pal.clrHover;
    pData->clrBarHilite = pData->clrBtnHilite = pal.clrBorder;
    pData->clrBarText = pData->clrBtnText = pal.clrText;
    pData->clrGrayedText = pal.clrTextDisabled;
    pData->clrWindowFrame = pal.clrBorder;
    pData->clrHilite = pal.clrAccent;
    pData->clrTextHilite = WHITE;
    pData->clrBarWindow = pData->clrWindow = pal.clrField;
    pData->clrWindowText = pal.clrText;
    pData->clrCaptionText = WHITE;
    pData->clrMenuText = pal.clrText;
    pData->clrActiveCaption = pData->clrActiveCaptionGradient = pal.clrAccent;
    pData->clrInactiveCaption = pData->clrInactiveCaptionGradient = pal.clrCaption;
    pData->clrInactiveCaptionText = pal.clrTextDim;
    pData->clrActiveBorder = pData->clrInactiveBorder = pal.clrBorder;
    pData->clrHotLinkNormalText = pData->clrHotLinkHoveredText = RGB(86, 156, 214);

    ResetBrush(s_brShadow, pData->clrBtnShadow);
    ResetBrush(s_brHilite, pData->clrBtnHilite);
    ResetBrush(s_brWindow, pData->clrWindow);
    pData->hbrBtnShadow = (HBRUSH)s_brShadow.GetSafeHandle();
    pData->hbrBtnHilite = (HBRUSH)s_brHilite.GetSafeHandle();
    pData->hbrWindow = (HBRUSH)s_brWindow.GetSafeHandle();

    ResetBrush(pData->brBtnFace, pData->clrBtnFace);
    ResetBrush(pData->brBarFace, pData->clrBarFace);
    ResetBrush(pData->brActiveCaption, pData->clrActiveCaption);
    ResetBrush(pData->brInactiveCaption, pData->clrInactiveCaption);
    ResetBrush(pData->brHilite, pData->clrHilite);
    ResetBrush(pData->brBlack, pData->clrBtnDkShadow);
    ResetBrush(pData->brWindow, pData->clrWindow);
    ResetBrush(pData->brLight, pal.clrHover);
    ResetPen(pData->penHilite, pData->clrHilite);
    ResetPen(pData->penBarFace, pData->clrBarFace);
    ResetPen(pData->penBarShadow, pData->clrBarShadow);
}

void CToolVisualManager::OnUpdateSystemColors()
{
    SetGlobalColors();

    CMFCVisualManagerOfficeXP::OnUpdateSystemColors();

    // flat: one color per state, the borders of the highlights in the same color
    const UITheme::SPalette& pal = UITheme::GetPalette();
    m_clrBarBkgnd           = pal.clrBar;
    m_clrMenuLight          = pal.clrMenu;
    m_clrMenuRarelyUsed     = pal.clrMenu;
    m_clrHighlight          = pal.clrHover;
    m_clrHighlightDn        = pal.clrPressed;
    m_clrHighlightChecked   = pal.clrChecked;
    m_clrMenuItemBorder     = pal.clrHover;
    m_clrMenuBorder         = pal.clrMenuBorder;
    m_clrSeparator          = pal.clrBorder;
    m_clrPaneBorder         = pal.clrBorder;
    m_clrGripper            = pal.clrTextDisabled;
    m_clrInactiveTabText    = pal.clrTextDim;
    m_clrPressedButtonBorder = pal.clrPressed;

    ResetBrush(m_brBarBkgnd, m_clrBarBkgnd);
    ResetBrush(m_brMenuRarelyUsed, m_clrMenuRarelyUsed);
    ResetBrush(m_brMenuLight, m_clrMenuLight);
    ResetBrush(m_brHighlight, m_clrHighlight);
    ResetBrush(m_brHighlightDn, m_clrHighlightDn);
    ResetBrush(m_brHighlightChecked, m_clrHighlightChecked);
    ResetBrush(m_brTabBack, pal.clrBar);
    ResetBrush(m_brFloatToolBarBorder, pal.clrBorder);
    ResetPen(m_penSeparator, m_clrSeparator);
    ResetPen(m_penMenuItemBorder, m_clrMenuItemBorder);

    // made again from the gripper color when needed
    m_brGripperHorz.DeleteObject();
    m_brGripperVert.DeleteObject();

    // the arrows, checks and pane buttons MFC draws black
    CMenuImages::SetColor(CMenuImages::ImageBlack, UITheme::IsDark() ? pal.clrText : (COLORREF)-1);
}

COLORREF CToolVisualManager::GetWindowColor() const
{
    return UITheme::GetPalette().clrField;
}

void CToolVisualManager::DrawImage(CDC* pDC, CMenuImages::IMAGES_IDS id, const CRect& rect, BOOL bLight, BOOL bDisabled)
{
    CMenuImages::IMAGE_STATE eState = CMenuImages::ImageBlack;
    if(bDisabled)
        eState = CMenuImages::ImageGray;
    else if(bLight)
        eState = CMenuImages::ImageWhite;

    CMenuImages::Draw(pDC, id, rect, eState);
}

void CToolVisualManager::OnFillBarBackground(CDC* pDC, CBasePane* pBar, CRect rectClient, CRect rectClip, BOOL bNCArea)
{
    // the popup menus keep the image column of the base
    if(pBar && pBar->IsKindOf(RUNTIME_CLASS(CMFCPopupMenuBar)))
    {
        CMFCVisualManagerOfficeXP::OnFillBarBackground(pDC, pBar, rectClient, rectClip, bNCArea);
        return;
    }

    const UITheme::SPalette& pal = UITheme::GetPalette();
    if(pBar && pBar->IsKindOf(RUNTIME_CLASS(CMFCStatusBar)))
    {
        pDC->FillSolidRect(rectClient, pal.clrAccent);
        return;
    }

    pDC->FillSolidRect(rectClient, pal.clrBar);
}

void CToolVisualManager::OnDrawPaneBorder(CDC* /*pDC*/, CBasePane* /*pBar*/, CRect& /*rect*/)
{
    // no bevels around the bars
}

void CToolVisualManager::OnDrawMenuBorder(CDC* pDC, CMFCPopupMenu* /*pMenu*/, CRect rect)
{
    const COLORREF clr = UITheme::GetPalette().clrMenuBorder;
    pDC->Draw3dRect(rect, clr, clr);
    rect.DeflateRect(1, 1);
    pDC->Draw3dRect(rect, UITheme::GetPalette().clrMenu, UITheme::GetPalette().clrMenu);
}

COLORREF CToolVisualManager::GetHighlightedMenuItemTextColor(CMFCToolBarMenuButton* /*pButton*/)
{
    return UITheme::IsDark() ? WHITE : UITheme::GetPalette().clrText;
}

COLORREF CToolVisualManager::GetMenuItemTextColor(CMFCToolBarMenuButton* pButton, BOOL bHighlighted, BOOL bDisabled)
{
    if(bDisabled)
        return UITheme::GetPalette().clrTextDisabled;

    return bHighlighted ? GetHighlightedMenuItemTextColor(pButton) : UITheme::GetPalette().clrText;
}

COLORREF CToolVisualManager::GetToolbarButtonTextColor(CMFCToolBarButton* pButton, CMFCVisualManager::AFX_BUTTON_STATE state)
{
    if(pButton && (pButton->m_nStyle & TBBS_DISABLED))
        return UITheme::GetPalette().clrTextDisabled;

    if(state == ButtonsIsPressed && UITheme::IsDark())
        return WHITE;

    return UITheme::GetPalette().clrText;
}

void CToolVisualManager::OnDrawEditBorder(CDC* pDC, CRect rect, BOOL /*bDisabled*/, BOOL bIsHighlighted, CMFCToolBarEditBoxButton* /*pButton*/)
{
    const UITheme::SPalette& pal = UITheme::GetPalette();
    const COLORREF clr = bIsHighlighted ? pal.clrAccent : pal.clrBorder;
    pDC->Draw3dRect(rect, clr, clr);
}

COLORREF CToolVisualManager::OnDrawPaneCaption(CDC* pDC, CDockablePane* /*pBar*/, BOOL bActive, CRect rectCaption, CRect /*rectButtons*/)
{
    const UITheme::SPalette& pal = UITheme::GetPalette();
    pDC->FillSolidRect(rectCaption, bActive ? pal.clrAccent : pal.clrCaption);
    return bActive ? WHITE : pal.clrTextDim;
}

void CToolVisualManager::OnDrawCaptionButton(CDC* pDC, CMFCCaptionButton* pButton, BOOL bActive, BOOL bHorz, BOOL bMaximized, BOOL bDisabled, int nImageID)
{
    const UITheme::SPalette& pal = UITheme::GetPalette();
    CRect rect = pButton->GetRect();

    if(!bDisabled && (pButton->m_bPushed || pButton->m_bFocused || pButton->m_bDroppedDown))
    {
        COLORREF clrFill = bActive ? pal.clrAccentHover : pal.clrHover;
        if(pButton->m_bPushed)
            clrFill = bActive ? pal.clrChecked : pal.clrPressed;
        pDC->FillSolidRect(rect, clrFill);
    }

    CMenuImages::IMAGES_IDS id = nImageID < 0 ? pButton->GetIconID(bHorz, bMaximized) : (CMenuImages::IMAGES_IDS)nImageID;

    // white on the accent caption and in the dark look
    DrawImage(pDC, id, rect, bActive || UITheme::IsDark() || pButton->m_bPushed, bDisabled);
}

COLORREF CToolVisualManager::OnFillMiniFrameCaption(CDC* pDC, CRect rectCaption, CPaneFrameWnd* /*pFrameWnd*/, BOOL bActive)
{
    const UITheme::SPalette& pal = UITheme::GetPalette();
    pDC->FillSolidRect(rectCaption, bActive ? pal.clrAccent : pal.clrCaption);
    return bActive ? WHITE : pal.clrTextDim;
}

void CToolVisualManager::OnDrawMiniFrameBorder(CDC* pDC, CPaneFrameWnd* /*pFrameWnd*/, CRect rectBorder, CRect rectBorderSize)
{
    const UITheme::SPalette& pal = UITheme::GetPalette();
    pDC->Draw3dRect(rectBorder, pal.clrBorder, pal.clrBorder);

    const int nSize = max(max(rectBorderSize.left, rectBorderSize.right), max(rectBorderSize.top, rectBorderSize.bottom));
    for(int i = 1; i < nSize; ++i)
    {
        rectBorder.DeflateRect(1, 1);
        pDC->Draw3dRect(rectBorder, pal.clrBar, pal.clrBar);
    }
}

void CToolVisualManager::OnDrawPaneDivider(CDC* pDC, CPaneDivider* /*pSlider*/, CRect rect, BOOL /*bAutoHideMode*/)
{
    const UITheme::SPalette& pal = UITheme::GetPalette();
    pDC->FillSolidRect(rect, pal.clrBar);

    // a line in the middle shows where to drag
    CRect rectLine = rect;
    if(rect.Width() > rect.Height())
    {
        rectLine.top = rect.CenterPoint().y;
        rectLine.bottom = rectLine.top + 1;
    }
    else
    {
        rectLine.left = rect.CenterPoint().x;
        rectLine.right = rectLine.left + 1;
    }
    pDC->FillSolidRect(rectLine, pal.clrBorder);
}

void CToolVisualManager::OnEraseTabsArea(CDC* pDC, CRect rect, const CMFCBaseTabCtrl* /*pTabWnd*/)
{
    pDC->FillSolidRect(rect, UITheme::GetPalette().clrBar);
}

void CToolVisualManager::OnDrawTab(CDC* pDC, CRect rectTab, int iTab, BOOL bIsActive, const CMFCBaseTabCtrl* pTabWnd)
{
    const UITheme::SPalette& pal = UITheme::GetPalette();

    // the active tab has the color of the pane and a line of the accent on the side away from it
    pDC->FillSolidRect(rectTab, bIsActive ? pal.clrBack : pal.clrBar);
    if(bIsActive)
    {
        CRect rectLine = rectTab;
        if(pTabWnd->GetLocation() == CMFCBaseTabCtrl::LOCATION_BOTTOM)
            rectLine.top = rectLine.bottom - 2;
        else
            rectLine.bottom = rectLine.top + 2;
        pDC->FillSolidRect(rectLine, pal.clrAccent);
    }

    OnDrawTabContent(pDC, rectTab, iTab, bIsActive, pTabWnd, GetTabTextColor(pTabWnd, iTab, bIsActive));
}

void CToolVisualManager::OnDrawTabCloseButton(CDC* pDC, CRect rect, const CMFCBaseTabCtrl* /*pTabWnd*/, BOOL bIsHighlighted, BOOL bIsPressed, BOOL bIsDisabled)
{
    const UITheme::SPalette& pal = UITheme::GetPalette();
    if(bIsPressed || bIsHighlighted)
        pDC->FillSolidRect(rect, bIsPressed ? pal.clrPressed : pal.clrHover);

    DrawImage(pDC, CMenuImages::IdClose, rect, UITheme::IsDark() || bIsPressed, bIsDisabled);
}

COLORREF CToolVisualManager::GetTabTextColor(const CMFCBaseTabCtrl* /*pTabWnd*/, int /*iTab*/, BOOL bIsActive)
{
    const UITheme::SPalette& pal = UITheme::GetPalette();
    return bIsActive ? pal.clrText : pal.clrTextDim;
}

void CToolVisualManager::OnDrawStatusBarPaneBorder(CDC* /*pDC*/, CMFCStatusBar* /*pBar*/, CRect /*rectPane*/, UINT /*uiID*/, UINT /*nStyle*/)
{
}

COLORREF CToolVisualManager::GetStatusBarPaneTextColor(CMFCStatusBar* /*pStatusBar*/, CMFCStatusBarPaneInfo* pPane)
{
    if(pPane && pPane->clrText != (COLORREF)-1)
        return pPane->clrText;

    return WHITE;
}

void CToolVisualManager::OnDrawStatusBarSizeBox(CDC* /*pDC*/, CMFCStatusBar* /*pStatBar*/, CRect /*rectSizeBox*/)
{
    // the frame border resizes the window
}

void CToolVisualManager::OnFillAutoHideButtonBackground(CDC* pDC, CRect rect, CMFCAutoHideButton* /*pButton*/)
{
    pDC->FillSolidRect(rect, UITheme::GetPalette().clrBar);
}

void CToolVisualManager::OnDrawAutoHideButtonBorder(CDC* pDC, CRect rectBounds, CRect /*rectBorderSize*/, CMFCAutoHideButton* /*pButton*/)
{
    // a thin line along the pinned pane
    CRect rectLine = rectBounds;
    rectLine.top = rectLine.bottom - 2;
    pDC->FillSolidRect(rectLine, UITheme::GetPalette().clrBorder);
}

COLORREF CToolVisualManager::GetAutoHideButtonTextColor(CMFCAutoHideButton* /*pButton*/)
{
    return UITheme::GetPalette().clrText;
}

COLORREF CToolVisualManager::GetPropertyGridGroupColor(CMFCPropertyGridCtrl* /*pPropList*/)
{
    return UITheme::GetPalette().clrGroup;
}

COLORREF CToolVisualManager::GetPropertyGridGroupTextColor(CMFCPropertyGridCtrl* /*pPropList*/)
{
    return UITheme::GetPalette().clrText;
}

void CToolVisualManager::GetSmartDockingBaseGuideColors(COLORREF& clrBaseGroupBackground, COLORREF& clrBaseGroupBorder)
{
    clrBaseGroupBackground = UITheme::GetPalette().clrBar;
    clrBaseGroupBorder = UITheme::GetPalette().clrAccent;
}

IMPLEMENT_SERIAL(CToolBarEditBox, CMFCToolBarEditBoxButton, 1)

CToolBarEditBox::CToolBarEditBox()
{
}

CToolBarEditBox::CToolBarEditBox(UINT uiID, int iImage, DWORD dwStyle, int iWidth)
: CMFCToolBarEditBoxButton(uiID, iImage, dwStyle, iWidth)
{
}

HBRUSH CToolBarEditBox::OnCtlColor(CDC* pDC, UINT /*nCtlColor*/)
{
    static CBrush s_brWhite(RGB(255, 255, 255));

    pDC->SetTextColor(RGB(20, 20, 20));
    pDC->SetBkColor(RGB(255, 255, 255));
    return (HBRUSH)s_brWhite.GetSafeHandle();
}
