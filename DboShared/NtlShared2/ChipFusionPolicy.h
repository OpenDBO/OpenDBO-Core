#pragma once
// Chip Fusion: three chips of the same level (and, by default, the same family) are fused at a scouter merchant into one
// chip of the next level. Pure rules shared by the GameServer and the client, with no engine dependencies. The server is
// the only authority; the client uses the same rules to pre-check its window.
//
// The chips are a block of item table rows that the server owner creates:
//   id = FirstChip + family * LevelCount + (level - 1),   family 0..FamilyCount-1, level 1..LevelCount
// e.g. FirstChip 99710001, 8 families x 4 levels = 99710001..99710032. The server reads the block from [CHIP_FUSION] in
// its ini and sends it to the client at login (GU_CHIP_FUSION_INFO_NFY); with the feature off nothing is sent and the
// NPC menu entry stays hidden.
#include <cstdint>

namespace chip_fusion_policy
{
    enum : std::uint32_t
    {
        INVALID_CHIP = 0xFFFFFFFFu,
        INPUT_COUNT = 3u,
        MAX_FAMILIES = 32u,
        MAX_LEVELS = 8u,
    };

    struct Config
    {
        bool bEnabled;
        std::uint32_t firstChip;                    // table index of family 0, level 1
        std::uint32_t familyCount;                  // 1..MAX_FAMILIES
        std::uint32_t levelCount;                   // 2..MAX_LEVELS
        int nSuccessPercent;                        // 0..100
        std::uint32_t adwCost[MAX_LEVELS + 1];      // index = target level (2..levelCount); [0], [1] unused
        int nFailConsumes;                          // 0..3 units destroyed on a failed roll
        bool bRequireSameFamily;                    // false: any families of one level, result family = random among the inputs
        float fMaxNpcDistance;                      // metres; <= 0 uses the engine NPC interaction distance
        unsigned int dwCooldownMs;                  // per player, between two attempts

        Config() : bEnabled(false), firstChip(INVALID_CHIP), familyCount(8), levelCount(4), nSuccessPercent(40), nFailConsumes(3),
            bRequireSameFamily(true), fMaxNpcDistance(0.0f), dwCooldownMs(1000)
        {
            for (unsigned i = 0; i <= MAX_LEVELS; ++i) adwCost[i] = 0;
            adwCost[2] = 1000000u; adwCost[3] = 3000000u; adwCost[4] = 5000000u;
        }
    };

    // Process-wide configuration: the server's [CHIP_FUSION], or what the server sent to the client.
    inline Config& Cfg() { static Config s_config; return s_config; }

    // Clamps every value; a chip block that does not fit in 32 bits or an invalid first chip disables the feature.
    inline Config Sanitize(Config c)
    {
        if (c.familyCount < 1) c.familyCount = 1;
        if (c.familyCount > MAX_FAMILIES) c.familyCount = MAX_FAMILIES;
        if (c.levelCount < 2) c.levelCount = 2;
        if (c.levelCount > MAX_LEVELS) c.levelCount = MAX_LEVELS;
        if (c.nSuccessPercent < 0) c.nSuccessPercent = 0;
        if (c.nSuccessPercent > 100) c.nSuccessPercent = 100;
        if (c.nFailConsumes < 0) c.nFailConsumes = 0;
        if (c.nFailConsumes > int(INPUT_COUNT)) c.nFailConsumes = int(INPUT_COUNT);
        if (c.fMaxNpcDistance < 0.0f) c.fMaxNpcDistance = 0.0f;
        if (c.dwCooldownMs > 60000u) c.dwCooldownMs = 60000u;
        c.adwCost[0] = 0; c.adwCost[1] = 0;
        for (unsigned l = c.levelCount + 1; l <= MAX_LEVELS; ++l) c.adwCost[l] = 0;
        const std::uint64_t last = std::uint64_t(c.firstChip) + std::uint64_t(c.familyCount) * c.levelCount - 1u;
        if (c.firstChip == 0 || c.firstChip == INVALID_CHIP || last >= INVALID_CHIP) c.bEnabled = false;
        return c;
    }

    inline std::uint32_t LastChip(const Config& c) { return c.firstChip + c.familyCount * c.levelCount - 1u; }
    inline bool IsFusionChip(const Config& c, std::uint32_t tblidx)
    {
        return c.firstChip != INVALID_CHIP && tblidx >= c.firstChip && tblidx <= LastChip(c);
    }
    inline int Family(const Config& c, std::uint32_t tblidx) { return IsFusionChip(c, tblidx) ? int((tblidx - c.firstChip) / c.levelCount) : -1; }
    inline int Level(const Config& c, std::uint32_t tblidx) { return IsFusionChip(c, tblidx) ? int((tblidx - c.firstChip) % c.levelCount) + 1 : 0; }
    inline std::uint32_t ChipId(const Config& c, int family, int level)
    {
        if (family < 0 || family >= int(c.familyCount) || level < 1 || level > int(c.levelCount)) return INVALID_CHIP;
        return c.firstChip + std::uint32_t(family) * c.levelCount + std::uint32_t(level - 1);
    }

    // Cost of one attempt producing a chip of targetLevel; INVALID_CHIP (0xFFFFFFFF) for an impossible target.
    inline std::uint32_t CostForTarget(const Config& c, int targetLevel)
    {
        if (targetLevel < 2 || targetLevel > int(c.levelCount)) return 0xFFFFFFFFu;
        return c.adwCost[targetLevel];
    }

    // Reason byte of GU_CHIP_FUSION_RES. Values are protocol: append only.
    enum Reason : std::uint8_t
    {
        REASON_FUSED = 0,           // success: inputs consumed, one chip of the next level created
        REASON_FAILED_ROLL = 1,     // failed roll: zeni spent, FailConsumes units destroyed
        REASON_DISABLED = 2,
        REASON_INVALID_CHIP = 3,
        REASON_MAX_LEVEL = 4,
        REASON_LEVEL_MISMATCH = 5,
        REASON_FAMILY_MISMATCH = 6,
        REASON_NO_ZENI = 7,
        REASON_TOO_FAR = 8,         // NPC missing, not a scouter merchant, or out of range
        REASON_BUSY = 9,            // cooldown between attempts
        REASON_INVENTORY_FULL = 10,
        REASON_ITEM_LOCKED = 11,    // locked, sealed, unidentified, timed, reserved or not in the bag
        REASON_STATE_BLOCKED = 12,  // trade, private shop, fainting, teleporting, not a normal world
        REASON_STACK_TOO_SMALL = 13,
        REASON_COUNT
    };

    // Validation of the three chip table indices, in the order the client hints are shown.
    inline Reason ValidateInputs(const Config& c, const std::uint32_t ids[INPUT_COUNT])
    {
        if (!c.bEnabled) return REASON_DISABLED;
        for (unsigned i = 0; i < INPUT_COUNT; ++i)
            if (!IsFusionChip(c, ids[i])) return REASON_INVALID_CHIP;
        if (c.bRequireSameFamily)
            for (unsigned i = 1; i < INPUT_COUNT; ++i)
                if (Family(c, ids[i]) != Family(c, ids[0])) return REASON_FAMILY_MISMATCH;
        for (unsigned i = 1; i < INPUT_COUNT; ++i)
            if (Level(c, ids[i]) != Level(c, ids[0])) return REASON_LEVEL_MISMATCH;
        if (Level(c, ids[0]) >= int(c.levelCount)) return REASON_MAX_LEVEL;
        return REASON_FUSED;
    }

    // Slot references: (place, pos) of each input unit. Several slots may share one stack if it holds enough units.
    struct SlotRef { std::uint8_t byPlace; std::uint8_t byPos; };
    inline bool SameRef(const SlotRef& a, const SlotRef& b) { return a.byPlace == b.byPlace && a.byPos == b.byPos; }

    // How many of the 3 slots reference the same stack as slot i.
    inline unsigned UsesOfRef(const SlotRef refs[INPUT_COUNT], unsigned i)
    {
        unsigned n = 0;
        for (unsigned k = 0; k < INPUT_COUNT; ++k) if (SameRef(refs[k], refs[i])) ++n;
        return n;
    }

    // stackCounts[i] = current stack count of the item at refs[i]. True when every stack holds the units asked from it.
    inline bool StackUsageOk(const SlotRef refs[INPUT_COUNT], const unsigned stackCounts[INPUT_COUNT])
    {
        for (unsigned i = 0; i < INPUT_COUNT; ++i)
            if (stackCounts[i] == 0 || UsesOfRef(refs, i) > stackCounts[i]) return false;
        return true;
    }

    // roll in [0, 100): success when roll < SuccessPercent.
    inline bool RollSuccess(const Config& c, unsigned roll0to99) { return roll0to99 < unsigned(c.nSuccessPercent); }

    // Success consumes all 3 units; a failed roll consumes the first FailConsumes slots.
    inline bool SlotConsumed(const Config& c, bool success, unsigned slot)
    {
        return slot < INPUT_COUNT && (success || slot < unsigned(c.nFailConsumes));
    }

    // Units to remove from the stack at refs[i], summed over every slot that references it. Apply once per stack.
    inline unsigned UnitsToRemoveFromRef(const Config& c, bool success, const SlotRef refs[INPUT_COUNT], unsigned i)
    {
        unsigned n = 0;
        for (unsigned k = 0; k < INPUT_COUNT; ++k)
            if (SameRef(refs[k], refs[i]) && SlotConsumed(c, success, k)) ++n;
        return n;
    }

    // True for the first slot that references a given stack.
    inline bool FirstRefOfStack(const SlotRef refs[INPUT_COUNT], unsigned i)
    {
        for (unsigned k = 0; k < i; ++k) if (SameRef(refs[k], refs[i])) return false;
        return true;
    }

    // Result chip on success. pickIndex (0..2, random on the server) chooses the family when families may differ.
    inline std::uint32_t ResultChip(const Config& c, const std::uint32_t ids[INPUT_COUNT], unsigned pickIndex)
    {
        int family = Family(c, ids[0]);
        if (!c.bRequireSameFamily) family = Family(c, ids[pickIndex % INPUT_COUNT]);
        return ChipId(c, family, Level(c, ids[0]) + 1);
    }

    // English texts shown by the client.
    inline const wchar_t* ReasonText(unsigned reason)
    {
        switch (reason)
        {
        case REASON_FUSED: return L"Fusion successful! You received a higher level chip.";
        case REASON_FAILED_ROLL: return L"Fusion failed. The chips were lost in the process.";
        case REASON_DISABLED: return L"Chip Fusion is not available right now.";
        case REASON_INVALID_CHIP: return L"Only fusion chips can be fused.";
        case REASON_MAX_LEVEL: return L"These chips are already at the maximum level.";
        case REASON_LEVEL_MISMATCH: return L"The 3 chips must have the same level.";
        case REASON_FAMILY_MISMATCH: return L"The 3 chips must be of the same type.";
        case REASON_NO_ZENI: return L"You do not have enough Zeni for this fusion.";
        case REASON_TOO_FAR: return L"You are too far from the scouter merchant.";
        case REASON_BUSY: return L"Please wait a moment before the next fusion.";
        case REASON_INVENTORY_FULL: return L"Your inventory is full. Free one slot for the new chip.";
        case REASON_ITEM_LOCKED: return L"One of the chips cannot be used right now.";
        case REASON_STATE_BLOCKED: return L"You cannot use Chip Fusion right now.";
        case REASON_STACK_TOO_SMALL: return L"You do not have enough chips in that stack.";
        }
        return L"Fusion failed.";
    }
}
