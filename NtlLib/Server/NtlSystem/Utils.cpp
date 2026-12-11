//***********************************************************************************
//
//	File		:	Utils.cpp
//
//	Begin		:	2006-03-24
//
//	Copyright	:	¨Ï NTL-Inc Co., Ltd
//
//	Author		:
//
//	Desc		:	
//
//***********************************************************************************


#include "stdafx.h"
#include <stdlib.h>
#include "Utils.h"

#if defined(_WIN32)
#include <bcrypt.h>
#pragma comment(lib, "bcrypt.lib")
#else
#include <sys/random.h>
#endif


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
bool CreateAuthKey(void* pvAuthKey, BYTE byLength)
{
	if (byLength == 0 || nullptr == pvAuthKey)
	{
		NTL_LOG_ASSERT("AuthKey = %016x, byLength = %u", pvAuthKey, byLength);
		return false;
	}

	// the key goes to the client, so it must not be guessable: draw it from the system CSPRNG
	static constexpr char s_achAlphabet[] = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz";
	constexpr unsigned int uiAlphabetSize = sizeof(s_achAlphabet) - 1;
	static_assert(uiAlphabetSize > 0 && uiAlphabetSize <= 256, "the alphabet must fit the values of one random byte");
	// bytes from here up are drawn again, so every character is equally likely
	constexpr unsigned int uiRejectFrom = 256 - (256 % uiAlphabetSize);

	char* pBuffer = static_cast<char*>(pvAuthKey);
	BYTE abyRandom[64];
	BYTE byFilled = 0;

	while (byFilled < byLength)
	{
#if defined(_WIN32)
		const bool bDrawn = BCRYPT_SUCCESS(BCryptGenRandom(NULL, abyRandom, sizeof(abyRandom), BCRYPT_USE_SYSTEM_PREFERRED_RNG));
#else
		// up to 256 bytes getrandom() returns all of them or fails
		const bool bDrawn = getrandom(abyRandom, sizeof(abyRandom), 0) == static_cast<ssize_t>(sizeof(abyRandom));
#endif
		if (!bDrawn)
		{
			NTL_LOG_ASSERT("the system random generator failed, byLength = %u", byLength);
			memset(pvAuthKey, 0, byLength);
			return false;
		}

		for (size_t i = 0; i < sizeof(abyRandom) && byFilled < byLength; ++i)
		{
			if (abyRandom[i] < uiRejectFrom)
				pBuffer[byFilled++] = s_achAlphabet[abyRandom[i] % uiAlphabetSize];
		}
	}

	SecureZeroMemory(abyRandom, sizeof(abyRandom));

	return true;
}

//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
int GenerateUIntIdFromString(const char * cptr)
{
	if ( NULL == cptr )
		return 0;


	char *ptr = const_cast<char*>(cptr);

	int id = 0;

	while (*ptr != 0)
	{
		id = ( id << 1 ) ^ ( static_cast<int>(*ptr) );

		ptr ++;
	};

	return id;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
bool ConvertTimeLength(DWORD dwMillisecs, sNTL_TIME_LENGTH* pTimeLength)
{
#ifdef _DEVEL
	if (FALSE != IsBadWritePtr(pTimeLength, sizeof(*pTimeLength)))
#else
	if (NULL == pTimeLength)
#endif
	{
		NTL_LOG_ASSERT("pTimeLength = %016x", pTimeLength);
		return false;
	}

	DWORD dwTemp = 0;

	pTimeLength->wMillisecs = (WORD)(dwMillisecs % 1000);
	dwTemp = dwMillisecs / 1000;

	pTimeLength->bySecs = (BYTE)(dwTemp % 60);
	dwTemp = dwTemp / 60;

	pTimeLength->byMins = (BYTE)(dwTemp % 60);
	dwTemp = dwTemp / 60;

	pTimeLength->byHours = (BYTE)(dwTemp % 24);
	dwTemp = dwTemp / 24;

	pTimeLength->wDays = (WORD)dwTemp;

	return true;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
//long round( const double x )
//{
//	if( x < LONG_MIN - 0.5 )
//	{
//		NTL_LOG_ASSERT( "fail: x(%u) >= LONG_MIN - 0.5", x );
//		return (long)x;
//	}
//
//	if( x > LONG_MAX + 0.5 )
//	{
//		NTL_LOG_ASSERT( "fail: x <= LONG_MAX + 0.5", x );
//		return (long)x;
//	}
//
//	if( 0 <= x )
//	{
//		return (long) ( x + 0.5 );
//	}
//
//	return (long) ( x - 0.5 );
//}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
float NtlRound(float fValue)
{
	return fValue + 0.5f;
}

//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
float NtlRoundUp(float fValue)
{
	if (fValue >= 0.0)
		return (float)ceil(fValue);
	else
		return (float)-0.0 - (float)ceil(-0.0 - fValue);
}

//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
long raising( const double a )
{
	return (int)a + (a - (float)(int)a > 0.0f ? 1 : 0);
}
