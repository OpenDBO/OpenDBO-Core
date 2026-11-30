#pragma once

/**
 * \ingroup ModelTool2
 * \brief Light or dark look of the panes and their controls
 *
 * The frame, menus, toolbars and pane captions come from the MFC visual manager. This draws what
 * it leaves to Windows: the pane backgrounds, their controls (with the Windows dark control themes)
 * and the title bar.
 */
namespace UITheme
{
    /// the colors of the frame, bars, menus, captions and tabs (drawn by CMTVisualManager)
    struct SPalette
    {
        COLORREF    clrBar;             ///< menu bar, toolbars, tab strips, dock site
        COLORREF    clrBack;            ///< pane background, active tab
        COLORREF    clrField;           ///< edits, lists, trees, property grid
        COLORREF    clrMenu;            ///< popup menus
        COLORREF    clrMenuBorder;
        COLORREF    clrHover;           ///< hot button or menu item
        COLORREF    clrPressed;
        COLORREF    clrChecked;         ///< toolbar button that is on
        COLORREF    clrAccent;          ///< active caption, status bar, active tab line
        COLORREF    clrAccentHover;
        COLORREF    clrText;
        COLORREF    clrTextDim;         ///< inactive captions and tabs
        COLORREF    clrTextDisabled;
        COLORREF    clrBorder;          ///< separators and frames
        COLORREF    clrCaption;         ///< inactive pane caption
        COLORREF    clrGroup;           ///< property grid groups
    };

    BOOL        IsDark();
    void        SetDark(BOOL bDark);
    const SPalette& GetPalette();

    COLORREF    GetBackColor();             ///< pane background
    COLORREF    GetFieldColor();            ///< edits, lists and trees
    COLORREF    GetTextColor();
    COLORREF    GetAccentColor();           ///< highlighted tree items

    /// themes every window of the tool and its controls for the current look, then redraws them
    void        ApplyToAllWindows();
    /// themes the window and every control under it
    void        ApplyToWindow(HWND hWnd);

    /// answer of a pane to WM_CTLCOLOR, NULL keeps the default colors
    HBRUSH      CtlColor(CDC* pDC, CWnd* pWnd, UINT nCtlColor);
    /// fills the background of a pane, FALSE when the default one is wanted
    BOOL        EraseBackground(CWnd* pWnd, CDC* pDC);
    /// NM_CUSTOMDRAW of a check box or radio in the dark look: glyph and text drawn here, TRUE when handled
    BOOL        DrawButton(NMHDR* pNMHDR, LRESULT* pResult);
}
