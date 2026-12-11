#pragma once

#include "NtlSharedDef.h"

//-----------------------------------------------------------------------------------
// NtlMascot 3.12.2014
//-----------------------------------------------------------------------------------

const DWORD		DBO_MAX_LENGTH_MASCOT_NAME_TEXT = 32;
const DWORD		DBO_MASCOT_MAX_SP				= 1000;
const int		GMT_MAX_PC_HAVE_MASCOT			= 40;
const int		DBO_MASCOT_MAX_SKILL_COUNT		= 4;
const int		DBO_MASCOT_MAX_LOOT				= 20;
const int		DBO_MASCOT_REMOTE_SELL_TAX_RATE	= 10;	// percent of a remote sale the server keeps when the skill gives no rate

enum eMASCOT_MODEL_TYPE
{
	MASCOT_MODEL_TYPE_ANIMAL,
	MASCOT_MODEL_TYPE_HUMAN_ANIMAL,
	MASCOT_MODEL_TYPE_DINOSAUR,
	MASCOT_MODEL_TYPE_ALIEN,
	MASCOT_MODEL_TYPE_ANDROID,
	MASCOT_MODEL_TYPE_ROBOT,
	MASCOT_MODEL_TYPE_DRAGON,
	MASCOT_MODEL_TYPE_DEVIL,
	MASCOT_MODEL_TYPE_UNDEAD,
	MASCOT_MODEL_TYPE_PLANT,
	MASCOT_MODEL_TYPE_INSECT,
	MASCOT_MODEL_TYPE_HUMAN,
	MASCOT_MODEL_TYPE_NAMEC,
	MASCOT_MODEL_TYPE_MAJIN,
	MASCOT_MODEL_TYPE_NON_LIVING,
	MASCOT_MODEL_TYPE_EGG,

	MASCOT_MODEL_TYPE_COUNT,
	MASCOT_MODEL_TYPE_FIRST = MASCOT_MODEL_TYPE_ANIMAL,
	MASCOT_MODEL_TYPE_LAST = MASCOT_MODEL_TYPE_COUNT - 1,
};

// GU_MASCOT_EMOTION_NFY / GU_MASCOT_EX_EMOTION_NFY byEmotionType (tw client: effect GME_Mascot_<name> over the mascot)
enum eMASCOT_EMOTION
{
	MASCOT_EMOTION_WORRY,
	MASCOT_EMOTION_RESPECT,
	MASCOT_EMOTION_WONDER,
	MASCOT_EMOTION_CHEER,
	MASCOT_EMOTION_DISAPPOINTMENT,
	MASCOT_EMOTION_HOORAY,
	MASCOT_EMOTION_BORED,
	MASCOT_EMOTION_MISS,
	MASCOT_EMOTION_SKILL,			// skill animation only, no effect

	MASCOT_EMOTION_COUNT,
	MASCOT_EMOTION_EFFECT_COUNT = MASCOT_EMOTION_SKILL,
};

// zeni a remote sale (mascot skill) pays for an item worth dwPrice; nTaxRate in percent. Shared so the
// remote sell window shows what the server pays.
inline DWORD Dbo_GetMascotRemoteSellPrice(DWORD dwPrice, int nTaxRate)
{
	if (dwPrice == 0)
		return 0;

	if (nTaxRate < 0)
		nTaxRate = 0;
	else if (nTaxRate > 100)
		nTaxRate = 100;

	// a sold item pays at least 1 zeni
	DWORD dwPaid = static_cast<DWORD>(static_cast<double>(dwPrice) * (100 - nTaxRate) / 100.0);
	return dwPaid > 0 ? dwPaid : 1;
}

// a sealed mascot (ITEM_TYPE_MASCOT_SEAL) keeps the mascot in the random options of the item, tw layout
enum eMASCOT_SEAL_OPTION
{
	MASCOT_SEAL_OPTION_TBLIDX,
	MASCOT_SEAL_OPTION_VP,				// max vp, the mascot comes back with full vp
	MASCOT_SEAL_OPTION_RANK,
	MASCOT_SEAL_OPTION_EXP,
	MASCOT_SEAL_OPTION_SKILL_FIRST,		// one option per skill slot
};


#pragma pack(1)
struct sMASCOT_DATA
{
	TBLIDX			tblidx;
	DWORD			dwCurVP;
	BYTE			index;//the pet index like slotid(skillindex) for skill
};

struct sMASCOT_DATA_EX
{
	TBLIDX			tblidx;

	WORD			wunknown;
	WORD			wunknown2;

	TBLIDX			itemTblidx;

	DWORD			dwCurVP;
	DWORD			dwMaxVP;

	DWORD			dwCurExp;

	BYTE			byItemRank;

	TBLIDX			skillTblidx[DBO_MASCOT_MAX_SKILL_COUNT];

	BYTE			byIndex;

	BYTE			byUnknown;
};

#pragma pack()



