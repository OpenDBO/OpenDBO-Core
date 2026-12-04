//-----------------------------------------------------------------------------
// Name: class CDevIL
// Desc: Loads one image into 32-bit BGRA pixels, top row first.
//
//       It used the DevIL SDK, which only ships for x86; it now reads the
//       image through the Windows Imaging Component (DDS, PNG, BMP, JPEG...).
//
// 2006.01.16 Peessi@hitel.net
//-----------------------------------------------------------------------------

#ifndef	__CDEVIL_H__
#define __CDEVIL_H__

#include <windows.h>
#include <vector>

class CDevIL
{
protected:

	INT					m_nWidth;
	INT					m_nHeight;
	INT					m_nBytes;			// bytes per pixel, always 4 once loaded

	std::vector<BYTE>	m_vecPic;			// BGRA pixels, top row first
	BYTE*				m_pPic;				// m_vecPic data, NULL when nothing is loaded

public:

	CDevIL();
	virtual ~CDevIL();

	void ClearMember();

	virtual BOOL Load( LPCTSTR szFilename );
	virtual void Unload();

	// Operation
	BOOL	GetPixel( INT x, INT y, BYTE* pRed, BYTE* pGreen, BYTE* pBlue, BYTE* pAlpha );

	// query
	BOOL	IsLoaded()				{ return m_pPic != NULL; }

	// access
	INT		GetWidth()				{ return m_nWidth; }
	INT		GetHeight()				{ return m_nHeight; }
	INT		GetBytesPerPixel()		{ return m_nBytes; }
};

#endif // __CDEVIL_H__
