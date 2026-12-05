//-----------------------------------------------------------------------------
// Name: class CDevIL
// Desc: Loads one image into 32-bit BGRA pixels through the Windows Imaging
//       Component.
//
// 2004.08	  KlayMan@gs
// 2006.01.16 Peessi@hitel.net
//-----------------------------------------------------------------------------

#include "stdafx.h"					// for Windows MFC
#include "CDevIL.h"

#include <wincodec.h>
#include <atlbase.h>

#pragma comment(lib, "windowscodecs.lib")

CDevIL::CDevIL()
{
	ClearMember();
}

CDevIL::~CDevIL()
{
	Unload();
}

void CDevIL::ClearMember()
{
	m_nWidth	= 0;
	m_nHeight	= 0;
	m_nBytes	= 0;

	m_vecPic.clear();
	m_pPic		= NULL;
}

BOOL CDevIL::Load( LPCTSTR szFilename )
{
	Unload();

	// the caller may not have initialised COM on this thread; balance only our own call
	const HRESULT hrCom = CoInitializeEx( NULL, COINIT_APARTMENTTHREADED );

	BOOL bLoaded = FALSE;
	{
		CComPtr<IWICImagingFactory>		pFactory;
		CComPtr<IWICBitmapDecoder>		pDecoder;
		CComPtr<IWICBitmapFrameDecode>	pFrame;
		CComPtr<IWICBitmapSource>		pBGRA;
		UINT							uWidth = 0, uHeight = 0;

		if( SUCCEEDED( pFactory.CoCreateInstance( CLSID_WICImagingFactory ) ) &&
			SUCCEEDED( pFactory->CreateDecoderFromFilename( CStringW( szFilename ), NULL, GENERIC_READ, WICDecodeMetadataCacheOnDemand, &pDecoder ) ) &&
			SUCCEEDED( pDecoder->GetFrame( 0, &pFrame ) ) &&
			SUCCEEDED( WICConvertBitmapSource( GUID_WICPixelFormat32bppBGRA, pFrame, &pBGRA ) ) &&
			SUCCEEDED( pBGRA->GetSize( &uWidth, &uHeight ) ) && uWidth > 0 && uHeight > 0 )
		{
			const UINT uStride = uWidth * 4;
			m_vecPic.resize( (size_t)uStride * uHeight );
			if( SUCCEEDED( pBGRA->CopyPixels( NULL, uStride, (UINT)m_vecPic.size(), m_vecPic.data() ) ) )
			{
				m_nWidth	= (INT)uWidth;
				m_nHeight	= (INT)uHeight;
				m_nBytes	= 4;
				m_pPic		= m_vecPic.data();
				bLoaded		= TRUE;
			}
		}
	}

	if( SUCCEEDED( hrCom ) )
		CoUninitialize();

	if( !bLoaded )
		Unload();

	return bLoaded;
}

void CDevIL::Unload()
{
	ClearMember();
}

BOOL CDevIL::GetPixel( INT x, INT y, BYTE* pRed, BYTE* pGreen, BYTE* pBlue, BYTE* pAlpha )
{
	if( m_pPic && x >= 0 && x < m_nWidth && y >= 0 && y < m_nHeight )
	{
		const BYTE* pPixel = m_pPic + ( m_nWidth * m_nBytes ) * y + ( m_nBytes * x );
		*pRed	= pPixel[ 2 ];
		*pGreen = pPixel[ 1 ];
		*pBlue  = pPixel[ 0 ];
		*pAlpha = pPixel[ 3 ];
		return TRUE;
	}
	else
	{
		return FALSE;
	}
}
