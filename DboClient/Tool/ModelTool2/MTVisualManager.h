#pragma once

/**
 * \ingroup ModelTool2
 * \brief Flat look of the frame, in the dark or light colors of UITheme
 *
 * Draws the menu bar, popup menus, toolbars, pane captions, tabs and the status bar without the
 * gradients and bevels of the stock MFC looks. The Office XP manager underneath already draws
 * everything flat from a few colors: they are set here, with the MFC global colors the other
 * controls take theirs from.
 */
class CMTVisualManager : public CMFCVisualManagerOfficeXP
{
    DECLARE_DYNCREATE(CMTVisualManager)

public:
    CMTVisualManager();

    virtual void        OnUpdateSystemColors();
    virtual COLORREF    GetWindowColor() const;

    virtual void        OnFillBarBackground(CDC* pDC, CBasePane* pBar, CRect rectClient, CRect rectClip, BOOL bNCArea = FALSE);
    virtual void        OnDrawPaneBorder(CDC* pDC, CBasePane* pBar, CRect& rect);
    virtual void        OnDrawMenuBorder(CDC* pDC, CMFCPopupMenu* pMenu, CRect rect);
    virtual COLORREF    GetHighlightedMenuItemTextColor(CMFCToolBarMenuButton* pButton);
    virtual COLORREF    GetMenuItemTextColor(CMFCToolBarMenuButton* pButton, BOOL bHighlighted, BOOL bDisabled);
    virtual COLORREF    GetToolbarButtonTextColor(CMFCToolBarButton* pButton, CMFCVisualManager::AFX_BUTTON_STATE state);
    virtual void        OnDrawEditBorder(CDC* pDC, CRect rect, BOOL bDisabled, BOOL bIsHighlighted, CMFCToolBarEditBoxButton* pButton);

    virtual COLORREF    OnDrawPaneCaption(CDC* pDC, CDockablePane* pBar, BOOL bActive, CRect rectCaption, CRect rectButtons);
    virtual void        OnDrawCaptionButton(CDC* pDC, CMFCCaptionButton* pButton, BOOL bActive, BOOL bHorz, BOOL bMaximized, BOOL bDisabled, int nImageID = -1);
    virtual COLORREF    OnFillMiniFrameCaption(CDC* pDC, CRect rectCaption, CPaneFrameWnd* pFrameWnd, BOOL bActive);
    virtual void        OnDrawMiniFrameBorder(CDC* pDC, CPaneFrameWnd* pFrameWnd, CRect rectBorder, CRect rectBorderSize);
    virtual void        OnDrawPaneDivider(CDC* pDC, CPaneDivider* pSlider, CRect rect, BOOL bAutoHideMode);

    virtual void        OnEraseTabsArea(CDC* pDC, CRect rect, const CMFCBaseTabCtrl* pTabWnd);
    virtual void        OnDrawTab(CDC* pDC, CRect rectTab, int iTab, BOOL bIsActive, const CMFCBaseTabCtrl* pTabWnd);
    virtual void        OnDrawTabCloseButton(CDC* pDC, CRect rect, const CMFCBaseTabCtrl* pTabWnd, BOOL bIsHighlighted, BOOL bIsPressed, BOOL bIsDisabled);
    virtual COLORREF    GetTabTextColor(const CMFCBaseTabCtrl* pTabWnd, int iTab, BOOL bIsActive);

    virtual void        OnDrawStatusBarPaneBorder(CDC* pDC, CMFCStatusBar* pBar, CRect rectPane, UINT uiID, UINT nStyle);
    virtual COLORREF    GetStatusBarPaneTextColor(CMFCStatusBar* pStatusBar, CMFCStatusBarPaneInfo* pPane);
    virtual void        OnDrawStatusBarSizeBox(CDC* pDC, CMFCStatusBar* pStatBar, CRect rectSizeBox);

    virtual void        OnFillAutoHideButtonBackground(CDC* pDC, CRect rect, CMFCAutoHideButton* pButton);
    virtual void        OnDrawAutoHideButtonBorder(CDC* pDC, CRect rectBounds, CRect rectBorderSize, CMFCAutoHideButton* pButton);
    virtual COLORREF    GetAutoHideButtonTextColor(CMFCAutoHideButton* pButton);

    virtual COLORREF    GetPropertyGridGroupColor(CMFCPropertyGridCtrl* pPropList);
    virtual COLORREF    GetPropertyGridGroupTextColor(CMFCPropertyGridCtrl* pPropList);
    virtual void        GetSmartDockingBaseGuideColors(COLORREF& clrBaseGroupBackground, COLORREF& clrBaseGroupBorder);

protected:
    void    SetGlobalColors();
    void    DrawImage(CDC* pDC, CMenuImages::IMAGES_IDS id, const CRect& rect, BOOL bLight, BOOL bDisabled);
};

/**
 * \ingroup ModelTool2
 * \brief Edit box of a toolbar, always white with dark text so the numbers read in both looks
 *
 * The MFC one takes the window color of the look, dark in the dark one.
 */
class CMTToolBarEditBox : public CMFCToolBarEditBoxButton
{
    DECLARE_SERIAL(CMTToolBarEditBox)

public:
    CMTToolBarEditBox();
    CMTToolBarEditBox(UINT uiID, int iImage, DWORD dwStyle, int iWidth);

    virtual HBRUSH OnCtlColor(CDC* pDC, UINT nCtlColor);
};
