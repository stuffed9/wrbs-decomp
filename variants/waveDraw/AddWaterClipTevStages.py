# Spellings tried on waveDraw:AddWaterClipTevStages, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'K&R': [('void AddWaterClipTevStages(u8 stage, u8 texCoord, u8 texMap) {\n',
          'void AddWaterClipTevStages(stage, texCoord, texMap) u8 stage; u8 texCoord; u8 texMap; {\n')]}

TRIED = {'K&R': "2026-12-04: did not compile against the source's 25/1; seeded from an earlier agent's scratch file"}
