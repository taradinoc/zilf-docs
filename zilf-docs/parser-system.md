[← Back to Main Index](./index.md)

# Parser System
---

### ADD-WORD
**Usage:** `<ADD-WORD atom-or-string [part-of-speech] [value] [flags]>`

**Z-Machine Version:** 6 (primarily V6 YZIP; also usable in V3 with 4-byte lexical words)

ZIL parser library function that adds a word to the vocabulary with optional part-of-speech, value, and flags. Requires the Version 6 new parser (<SETG NEW-PARSER? T>).

To use ADD-WORD, the game must define bootstrap structures and functions: CLASSIFIED/CLASSIFICATIONS (global LIST of parts of speech), GET-CLASSIFICATION (FUNCTION returning a part-of-speech ID), DEFSTRUCT VERB-DATA, DEFSTRUCT VWORD, and a SET-DEFSTRUCT-FILE-DEFAULTS setup call. Two compilation flags control vocabulary layout: WORD-FLAGS-IN-TABLE (creates WORD-FLAG-TABLE) and ONE-BYTE-PARTS-OF-SPEECH (1-byte vs. 2-byte classification field).

> **Note:** Note that zillib (ZILF's standard library) does not support the new parser. Infocom used the new parser in Arthur, Shogun, Zork Zero, Abyss, and Restaurant. Common word flags include FIRST-PERSON (8), PLURAL-FLAG (16), SECOND-PERSON (32), THIRD-PERSON (64), PRESENT-TENSE (256), PAST-TENSE (512), FUTURE-TENSE (1024), and POSSESSIVE (16384).

**See Also:** [`NEW-ADD-WORD`](#new-add-word), [`NewParserArchitecture`](#newparserarchitecture), [`NewParserPartsOfSpeech`](#version-6-new-parser-parts-of-speech), [`NewParserWordFlags`](#version-6-new-parser-word-flags), [`VOC`](#voc)

---

### ADJ-SYNONYM
**Usage:** `<ADJ-SYNONYM original synonyms ...>`

**Z-Machine Version:** 3 (ZIP only)

**Alias of:** [`SYNONYM`](#synonym)

ZIL parser library function that creates one or more synonyms to the original adjective. ZILF treats ADJ-SYNONYM as an alias to SYNONYM.

> **Note:** Note that due to the way words, especially adjectives and nouns, are stored in the vocabulary synonyms for adjectives only work in version 3 (ZIP) games.

---

### BIT-SYNONYM
**Usage:** `<BIT-SYNONYM first synonyms ...>`

ZIL parser library function that creates synonyms to flag-bits.

**See Also:** [`PropFlags`](./object-system.md#flags)

---

### BUZZ
**Usage:** `<BUZZ atoms ...>`

ZIL parser library function that creates words in the vocabulary with the part-of-speech BUZZ.

> **Note:** These are words that can be ignored by the parser or have special handling in the parser.

**See Also:** [`SYNTAX`](#syntax)

---

### DIR-SYNONYM
**Usage:** `<DIR-SYNONYM original synonyms ...>`

**Alias of:** [`SYNONYM`](#synonym)

ZIL parser library function that creates one or more synonyms to the original direction.

> **Note:** ZILF treats DIR-SYNONYM as an alias to SYNONYM.

---

### DIRECTIONS
**Usage:** `<DIRECTIONS atoms ...>`

ZIL parser library function that creates words in the vocabulary with the part-of-speech DIRECTION.

> **Note:** DIRECTIONS are often defined in the parser and the order is usually tightly tied to the parser. Be careful if you change these. You can use DIR-SYNONYM if you, for example, want to add FORE, AFT, PORT and STARBOARD.

**See Also:** [`MAP-DIRECTIONS`](./z-code-built-ins.md#map-directions), [`SYNTAX`](#syntax)

---

### NEW-ADD-WORD
**Usage:** `<NEW-ADD-WORD atom-or-string [type] [value] [flags]>`

**Z-Machine Version:** 6 (primarily V6 YZIP; also usable in V3 with 4-byte lexical words)

**Alias of:** [`ADD-WORD`](#add-word)

ZIL parser library function that is an alias to ADD-WORD.

---

### PREP-SYNONYM
**Usage:** `<PREP-SYNONYM original synonyms ...>`

**Alias of:** [`SYNONYM`](#synonym)

ZIL parser library function that creates one or more synonyms to the original preposition.

> **Note:** ZILF treats PREP-SYNONYM as an alias to SYNONYM.

---

### SYNONYM
**Usage:** `<SYNONYM original synonyms ...>`

ZIL parser library function that creates one or more synonyms to the original verb, adjective, preposition or direction. Instead of  SYNONYM it is also possible to use VERB-SYNONYM, ADJ-SYNONYM, PREP-SYNONYM and DIR-SYNONYM for verbs, adjectives, prepositions and directions respectively, ZILF handles them all like aliases to SYNONYM.

> **Note:** Note that due to the way words, especially adjectives and nouns,  are stored in the vocabulary synonyms for adjectives only work in version 3 (ZIP) games.

**See Also:** [`ADJ-SYNONYM`](#adj-synonym), [`DIR-SYNONYM`](#dir-synonym), [`PREP-SYNONYM`](#prep-synonym), [`SYNTAX`](#syntax), [`VERB-SYNONYM`](#verb-synonym)

---

### SYNTAX
**Usage:** `SYNTAX`

**Alternative Usage:** `<SYNTAX verb [prep1] [OBJECT] [(FIND flag-name)] [(search-flags ...)] [prep2] [OBJECT] [(FIND flag-name)] [(search-flags ...)] = action-routine-name [preaction-routine-name]>`

ZIL parser library function that  defines a verb-phrase and specifies which action-routine-name should be called when an input matches this verb-phrase. A SYNTAX must contain a verb and an action-routine-name. Optionally it can contain one direct noun-phrase, the first token OBJECT, and one indirect noun-phrase, the second token OBJECT. Each noun-phrase can also have a corresponding preposition, prep1 and prep2 respectively.

The noun-phrases can have FIND and search, search-flags, conditions defined. The token FIND means that the OBJECT must have the flag-name bit set. If there is only one OBJECT in the scope that meets the FIND condition the parser makes a GWIM (“Get what I mean”). For example if there is only one door in the room with the DOORBIT set an OPEN assumes that you mean that door.

One special case of FIND is when there is no indirect OBJECT but the SYNTAX ends with a preposition. In these cases a special bit, KLUDGEBIT (or ROOMBIT), is used so that the player can type sentences like “turn machine on” (<SYNTAX TURN OBJECT (FIND DEVICEBIT) ON OBJECT (FIND KLUDGEBIT) = V-TURN-ON>).

The search-flags HAVE, MANY and TAKE define the following rules for the OBJECT:

*  HAVE indicates that the OBJECT must be in the player’s inventory (or inside open containers in  the player’s inventory). If the OBJECT is not in the inventory the parser fails and prints something like “You don’t have the x,”.

*  MANY indicates that is possible to use multiple OBJECTs with this verb.

*  TAKE indicates that if the OBJECT is not in  the player’s inventory but takeable the parser attempts to take the OBJECT, a so-called implicit take is performed, before
continuing (the OBJECT is moved to the player’s inventory and the parser prints something like “[Taken.]”).

The search-flags CARRIED, HELD, IN-ROOM and ON-GROUND can be seen as hints to the parser where to first look for the OBJECT. These flags define the scope for the search. Note that these flags are only hints to the parser and if the OBJECT is not in the defined scope the parser continues the search in the other scopes before it fails. The default value for scope is that all flags are set.

*  CARRIED means to search  for the OBJECT inside open containers in the player’s inventory.

*  HELD means to search for the OBJECT in the player’s inventory at top-level (not inside other containers).

*  IN-ROOM means to search for the OBJECT inside containers on the ground.

*  ON-GROUND means to search for the OBJECT on the ground at the top-level.

Finally after the token = (equal-sign) there is one or two ROUTINE-names specified, action-routine-name and preaction-routine-name (optional). By convention these handlers are usually named V-verb and PRE-verb, respectively.

The preaction-routine-name is fired before the OBJECTs action-routine and the
action-routine-name is fired after the OBJECTs action-routine. The preaction is usually
used to check the prerequisites for the verb, for example that you have a weapon before attacking something so you don’t have to check that in every attackable OBJECTs action-routine. The action-routine-name is usually used to handle response when the OBJECTs action-routine fails.

Each occurrence of an action-routine-name together with an optional preaction-routine-name must always have the same pattern (same action-routine-name can’t exist with different preaction-routine-names).

> **Note:** It is possible to replace the search-flags with the GVAL NEW-SFLAGS. This is used with the new parser in Arthur, Shogun and Zork Zero where the search-flags ALL, ROOM, HELD, CARRIED, IN-ROOM, ON-GROUND, EVERYWHERE, MOBY and ADJACENT are defined.

**See Also:** [`BUZZ`](#buzz), [`DIRECTIONS`](#directions), [`SYNONYM`](#synonym), [`SyntaxFlags`](#syntax-search--scope-flags), [`VOC`](#voc)

---

### VERB-SYNONYM
**Usage:** `<VERB-SYNONYM original synonyms ...>`

**Alias of:** [`SYNONYM`](#synonym)

ZIL parser library function that creates one or more synonyms to the original verb.

> **Note:** ZILF treats VERB-SYNONYM as an alias to SYNONYM.

---

### VOC
**Usage:** `<VOC string [part-of-speech]>`

ZIL parser library function that  inserts the string in the game vocabulary (dictionary). Normally there is no need to define the vocabulary with VOC, the vocabulary is automatically updated with words when you define ROOMs, OBJECTs, SYNTAX, etc.

What follows below is a description of the vocabulary when you use the standard parser library. The vocabulary description for the new parser (<SETG NEW-PARSER? T>) is in ADD-WORD.

The part-of-speech can be one of the following:

part-of-speech, Value, Description
<>, 0, None
BUZZ, 4, Buzz-word
PREP, 8, Preposition
DIR, 16, Direction
ADJ or ADJECTIVE, 32, Adjective
VERB, 64, Verb
NOUN or OBJECT, 128, Noun

The vocabulary then occupies 7 or 9 bytes, depending on version, per entry distributed as follows.

Version 3
Bytes 0-3, Word up to 6 Z-characters (5 bit)
Byte 4, PoS
Byte 5, Value
Byte 6, V2

Version 4-
Bytes 0-5, Word up to 9 Z-characters (5 bit)
Byte 6, PoS
Byte 7, V1
Byte 8, V2

For PoS, Byte 6 (or byte 4) contains the part-of-speech value (as above) plus if  the word is defined as a first part-of-speech in the first 2 bytes.

- 0, None
- 1, Verb first
- 2, Adjective first
- 3, Direction first

For V1, Byte 7 (or byte 5) contains the words value (id). Each part-of-speech can have 255 (65535 for NOUNs) unique words (synonyms have the same value as parent).

For V2, Byte 8 is used for NOUNs (V1 & V2 gives 2 bytes, 1-65535 OBJECTs).

The different part-of-speech and first definitions have all global values defined as:

- P1?OBJECT    0
- P1?VERB    1
- P1?ADJECTIVE   2
- P1?DIRECTION   3
- PS?BUZZ-WORD   4
- PS?PREPOSITION   8
- PS?DIRECTION  16
- PS?ADJECTIVE  32
- PS?VERB   64
- PS?OBJECT  128

**See Also:** [`ADD-WORD`](#add-word), [`PartOfSpeechConstants`](#part-of-speech-constants-p1--ps), [`PosP1Object`](#posp1object), [`PosPSObject`](#pospsobject), [`SYNTAX`](#syntax)

---

## Syntax Search & Scope Flags
*Search scope and behavior flags used in SYNTAX definitions.*

### FlagADJACENT
**Usage:** `ADJACENT`

Version 6 new-parser SYNTAX search flag (value 192) searching adjacent rooms/locations.

**See Also:** [`FlagNEWSFLAGS`](#flagnewsflags)

---

### FlagALL
**Usage:** `ALL`

Version 6 new-parser SYNTAX search flag (value 15 = ROOM + CARRIED) searching both the room and inventory.

**See Also:** [`FlagNEWSFLAGS`](#flagnewsflags)

---

### FlagCARRIED
**Usage:** `CARRIED`

SYNTAX scope flag to search inside open containers in the player's inventory.

---

### FlagEVERYWHERE
**Usage:** `EVERYWHERE`

Version 6 new-parser SYNTAX search flag (value 128) allowing an object to be matched anywhere in the game.

**See Also:** [`FlagNEWSFLAGS`](#flagnewsflags)

---

### FlagHAVE
**Usage:** `HAVE`

SYNTAX search flag requiring the object to be in the player's inventory.

---

### FlagHELD
**Usage:** `HELD`

SYNTAX scope flag to search in the player's top-level inventory.

---

### FlagINROOM
**Usage:** `IN-ROOM`

SYNTAX scope flag to search inside containers on the ground.

---

### FlagKLUDGEBIT
**Usage:** `KLUDGEBIT`

Special FIND bit used when a SYNTAX line ends with a preposition and has no indirect object.

---

### FlagMANY
**Usage:** `MANY`

SYNTAX search flag allowing multiple objects with the verb.

---

### FlagMOBY
**Usage:** `MOBY`

Version 6 new-parser SYNTAX search flag (value 128, synonym for EVERYWHERE) matching objects regardless of location.

**See Also:** [`FlagNEWSFLAGS`](#flagnewsflags)

---

### FlagNEWSFLAGS
**Usage:** `NEW-SFLAGS`

GVAL table used to define custom search flags in Version 6 new parser games.

**See Also:** [`FlagADJACENT`](#flagadjacent), [`FlagALL`](#flagall), [`FlagEVERYWHERE`](#flageverywhere), [`FlagMOBY`](#flagmoby), [`FlagOFFGROUND`](#flagoffground), [`FlagPOCKETS`](#flagpockets), [`FlagROOM`](#flagroom), [`NewParserArchitecture`](#newparserarchitecture)

---

### FlagOFFGROUND
**Usage:** `OFF-GROUND`

Version 6 new-parser SYNTAX search bit (value 2, implicit component of ROOM/IN-ROOM; not explicitly defined in NEW-SFLAGS).

**See Also:** [`FlagNEWSFLAGS`](#flagnewsflags)

---

### FlagONGROUND
**Usage:** `ON-GROUND`

SYNTAX scope flag to search on the ground at top-level.

---

### FlagPOCKETS
**Usage:** `POCKETS`

Version 6 new-parser SYNTAX search bit (value 8, implicit component of CARRIED; not explicitly defined in NEW-SFLAGS).

**See Also:** [`FlagNEWSFLAGS`](#flagnewsflags)

---

### FlagROOM
**Usage:** `ROOM`

Version 6 new-parser SYNTAX search flag (value 3 = ON-GROUND + OFF-GROUND) searching the current room.

**See Also:** [`FlagNEWSFLAGS`](#flagnewsflags)

---

### FlagTAKE
**Usage:** `TAKE`

SYNTAX search flag instructing the parser to attempt an implicit take if the object is not held.

---

## Part-of-Speech Constants (P1?* & PS?*)
*Standard parser global constants encoding the part-of-speech (PoS) byte in vocabulary entries: bits 0-1 (P1?*) identify which part-of-speech ID is stored in V1, and bits 2-7 (PS?*) mark part-of-speech membership.*

### PosP1Adjective
**Usage:** `P1?ADJECTIVE`

**Z-Machine Version:** Versions 1-3

Standard parser PoS constant (value 2; bits 0-1 = 2) indicating the adjective number is stored in vocabulary byte V1 (Versions 1-3).

---

### PosP1Direction
**Usage:** `P1?DIRECTION`

Standard parser PoS constant (value 3; bits 0-1 = 3) indicating the direction number is stored in vocabulary byte V1.

---

### PosP1Object
**Usage:** `P1?OBJECT`

Standard parser PoS constant (value 0; bits 0-1 = 0) indicating none, preposition, buzzword, or noun number is stored in vocabulary byte V1.

**See Also:** [`VOC`](#voc)

---

### PosP1Verb
**Usage:** `P1?VERB`

Standard parser PoS constant (value 1; bits 0-1 = 1) indicating the verb number is stored in vocabulary byte V1.

---

### PosPSAdjective
**Usage:** `PS?ADJECTIVE`

Standard parser PoS flag constant (value 32; bit 5) marking a vocabulary word as an adjective.

---

### PosPSBuzzWord
**Usage:** `PS?BUZZ-WORD`

**Alternative Usage:** `PS?BUZZWORD`

Standard parser PoS flag constant (value 4; bit 2) marking a vocabulary word as a buzzword.

---

### PosPSDirection
**Usage:** `PS?DIRECTION`

Standard parser PoS flag constant (value 16; bit 4) marking a vocabulary word as a direction.

---

### PosPSObject
**Usage:** `PS?OBJECT`

Standard parser PoS flag constant (value 128; bit 7) marking a vocabulary word as a noun (object).

**See Also:** [`VOC`](#voc)

---

### PosPSPreposition
**Usage:** `PS?PREPOSITION`

Standard parser PoS flag constant (value 8; bit 3) marking a vocabulary word as a preposition.

---

### PosPSVerb
**Usage:** `PS?VERB`

Standard parser PoS flag constant (value 64; bit 6) marking a vocabulary word as a verb.

---

## Version 6 New Parser Parts of Speech
*Part-of-speech classification atoms used with ADD-WORD, CLASSIFIED/CLASSIFICATIONS, and TERMINALS in the Version 6 new parser (NEW-PARSER? T).*

### NPPosADJ
**Usage:** `ADJ`

Version 6 new-parser part-of-speech atom for adjectives (classification ID 4 in Zork Zero, Shogun, Arthur, and Milliways).

---

### NPPosADV
**Usage:** `ADV`

Version 6 new-parser part-of-speech atom for adverbs (classification ID 136 packed in Zork Zero, 8 in Arthur and Milliways).

---

### NPPosAPOSTR
**Usage:** `APOSTR`

Version 6 new-parser part-of-speech atom for apostrophe/possessive markers (classification ID 16384 in Shogun and Milliways).

---

### NPPosARTICLE
**Usage:** `ARTICLE`

Version 6 new-parser part-of-speech atom for articles (classification ID 32770 packed in Shogun and Milliways).

---

### NPPosASKWORD
**Usage:** `ASKWORD`

Version 6 new-parser part-of-speech atom for question/ask words (classification ID 64 in Zork Zero, 4096 in Shogun, 8192 in Arthur and Milliways).

---

### NPPosCANDO
**Usage:** `CANDO`

Version 6 new-parser part-of-speech atom for auxiliary/modal verbs such as can/do (classification ID 256 in Shogun, 512 in Arthur and Milliways).

---

### NPPosCOMMA
**Usage:** `COMMA`

Version 6 new-parser part-of-speech atom for comma separators (classification ID 132 packed in Zork Zero, 8192 in Shogun, 1024 in Arthur and Milliways).

---

### NPPosENDOFINPUT
**Usage:** `END-OF-INPUT`

Version 6 new-parser part-of-speech atom marking end-of-input tokens (classification ID 192 packed in Zork Zero, 32776 in Shogun and Milliways, 32769 in Arthur).

---

### NPPosMISCWORD
**Usage:** `MISCWORD`

Version 6 new-parser part-of-speech atom for miscellaneous parser words (classification ID 160 packed in Zork Zero, 16 in Shogun, 32 in Arthur and Milliways).

---

### NPPosNOUN
**Usage:** `NOUN`

Version 6 new-parser part-of-speech atom for nouns (classification ID 2 in Zork Zero, Shogun, Arthur, and Milliways).

---

### NPPosOFWORD
**Usage:** `OFWORD`

Version 6 new-parser part-of-speech atom for the word 'of' (classification ID 129 packed in Zork Zero, 32769 packed in Shogun and Milliways).

---

### NPPosPARTICLE
**Usage:** `PARTICLE`

Version 6 new-parser part-of-speech atom for verb particles (classification ID 16 in Zork Zero, 1024 in Shogun, 2048 in Arthur and Milliways).

---

### NPPosPREP
**Usage:** `PREP`

Version 6 new-parser part-of-speech atom for prepositions (classification ID 32 in Zork Zero, 2048 in Shogun, 4096 in Arthur and Milliways).

---

### NPPosQUANT
**Usage:** `QUANT`

Version 6 new-parser part-of-speech atom for quantifiers (classification ID 144 packed in Zork Zero, 8 in Shogun, 16 in Arthur and Milliways).

---

### NPPosQUOTE
**Usage:** `QUOTE`

Version 6 new-parser part-of-speech atom for quotation delimiters (classification ID 130 packed in Zork Zero, 32772 in Shogun and Milliways, 16384 in Arthur).

---

### NPPosQWORD
**Usage:** `QWORD`

Version 6 new-parser part-of-speech atom for interrogative/Q-words (classification ID 128 in Shogun, 256 in Arthur and Milliways).

---

### NPPosTOBE
**Usage:** `TOBE`

Version 6 new-parser part-of-speech atom for forms of the verb 'to be' (classification ID 64 in Shogun, 128 in Arthur and Milliways).

---

### NPPosVERB
**Usage:** `VERB`

Version 6 new-parser part-of-speech atom for verbs (classification ID 1 in Zork Zero, Shogun, Arthur, and Milliways).

---

## Version 6 New Parser Word Flags
*Grammatical and parser behavior word flags passed to ADD-WORD and stored in WORD-FLAG-TABLE in the Version 6 new parser (NEW-PARSER? T).*

### WFlagDEFAULTOBJECT
**Usage:** `DEFAULT-OBJECT`

Version 6 new-parser word flag (value 65536) marking a default-object word flag in WORD-FLAG-TABLE.

---

### WFlagDONTORPHAN
**Usage:** `DONT-ORPHAN`

Version 6 new-parser word flag (value 32768) preventing parser orphaning for a word in WORD-FLAG-TABLE.

---

### WFlagFIRSTPERSON
**Usage:** `FIRST-PERSON`

Version 6 new-parser word flag (value 8) marking a first-person grammatical word in ADD-WORD / WORD-FLAG-TABLE.

---

### WFlagFUTURETENSE
**Usage:** `FUTURE-TENSE`

Version 6 new-parser word flag (value 1024) marking a future-tense verb form in ADD-WORD / WORD-FLAG-TABLE.

---

### WFlagPASTTENSE
**Usage:** `PAST-TENSE`

Version 6 new-parser word flag (value 512) marking a past-tense verb form in ADD-WORD / WORD-FLAG-TABLE.

---

### WFlagPLURALFLAG
**Usage:** `PLURAL-FLAG`

Version 6 new-parser word flag (value 16) marking a plural vocabulary word in ADD-WORD / WORD-FLAG-TABLE.

---

### WFlagPOSSESSIVE
**Usage:** `POSSESSIVE`

Version 6 new-parser word flag (value 16384) marking a possessive word form in ADD-WORD / WORD-FLAG-TABLE.

---

### WFlagPRESENTTENSE
**Usage:** `PRESENT-TENSE`

Version 6 new-parser word flag (value 256) marking a present-tense verb form in ADD-WORD / WORD-FLAG-TABLE.

---

### WFlagSECONDPERSON
**Usage:** `SECOND-PERSON`

Version 6 new-parser word flag (value 32) marking a second-person grammatical word in ADD-WORD / WORD-FLAG-TABLE.

---

### WFlagTHINGPNF
**Usage:** `THING-PNF`

Version 6 new-parser word flag (value 8192) used in Infocom Version 6 WORD-FLAG-TABLE entries.

---

### WFlagTHIRDPERSON
**Usage:** `THIRD-PERSON`

Version 6 new-parser word flag (value 64) marking a third-person grammatical word in ADD-WORD / WORD-FLAG-TABLE.

---

## Appendix D: Internal Parser Tables & New Parser
*Internal Z-machine dictionary, verb, syntax, action, preaction, and preposition table layouts, compiler vocabulary flags, and the Version 6 new parser architecture.*

### FlagOneBytePartsOfSpeech
**Usage:** `ONE-BYTE-PARTS-OF-SPEECH`

Compilation flag in the new parser controlling whether CLASSIFICATION-NUMBER occupies 1 byte (9-byte entry, e.g. Zork Zero) or 2 bytes (10-byte entry, e.g. Shogun/Arthur).

**See Also:** [`NewParserArchitecture`](#newparserarchitecture)

---

### FlagWordFlagsInTable
**Usage:** `WORD-FLAGS-IN-TABLE`

Compilation flag (default true in new parser) storing word flags in WORD-FLAG-TABLE instead of inline in each VWORD entry.

**See Also:** [`NewParserArchitecture`](#newparserarchitecture), [`TableWordFlagTable`](#tablewordflagtable)

---

### FnGetClassification
**Usage:** `<GET-CLASSIFICATION type>`

User-provided bootstrap FUNCTION required by the Version 6 new parser (NEW-PARSER? T) that returns the numeric part-of-speech classification ID for a given word type from CLASSIFIED/CLASSIFICATIONS.

**See Also:** [`NewParserArchitecture`](#newparserarchitecture), [`VarClassified`](#varclassified)

---

### FnMakeVword
**Usage:** `<MAKE-VWORD name class flags>`

User-provided bootstrap constructor FUNCTION/MACRO (generated by DEFSTRUCT VWORD) used by the Version 6 new parser to build vocabulary word entries from name, classification, and flags.

**See Also:** [`NewParserArchitecture`](#newparserarchitecture), [`StructVWORD`](#structvword)

---

### FnTERMINALS
**Usage:** `TERMINALS`

Game-defined function in the new parser that assigns part-of-speech CLASSIFICATION-NUMBER values and ordering (packing IDs that exceed 1 or 2 bytes with the high bit set).

**See Also:** [`NewParserArchitecture`](#newparserarchitecture), [`NewParserPartsOfSpeech`](#version-6-new-parser-parts-of-speech)

---

### NewParserArchitecture
**Usage:** `Version 6 New Parser (NEW-PARSER?)`

**Z-Machine Version:** 6 (primarily V6 YZIP; also usable in V3 with 4-byte lexical words)

Infocom Version 6 parser format (used in Arthur, Shogun, Zork Zero, Abyss, Milliways) replacing standard vocabulary/syntax tables with VWORD, VERB-DATA, WORD-FLAG-TABLE, and NEW-SFLAGS.

**See Also:** [`ADD-WORD`](#add-word), [`FlagNEWSFLAGS`](#flagnewsflags), [`FlagOneBytePartsOfSpeech`](#flagonebytepartsofspeech), [`FlagWordFlagsInTable`](#flagwordflagsintable), [`FnGetClassification`](#fngetclassification), [`FnMakeVword`](#fnmakevword), [`FnTERMINALS`](#fnterminals), [`NewParserPartsOfSpeech`](#version-6-new-parser-parts-of-speech), [`NewParserWordFlags`](#version-6-new-parser-word-flags), [`ResNewParser`](./reserved-symbols.md#resnewparser), [`StructVWORD`](#structvword), [`StructVerbData`](#structverbdata), [`TableWordFlagTable`](#tablewordflagtable), [`VarClassified`](#varclassified)

---

### StructVWORD
**Usage:** `VWORD`

DEFSTRUCT required by the new parser describing vocabulary entries (LEXICAL-WORD, SEMANTIC-STUFF, optional FLAGS, CLASSIFICATION-NUMBER).

**See Also:** [`FnMakeVword`](#fnmakevword), [`NewParserArchitecture`](#newparserarchitecture)

---

### StructVerbData
**Usage:** `VERB-DATA`

DEFSTRUCT required by the new parser describing 8-byte verb dispatch entries (0-object action, preposition, 1-object syntax table, 2-object syntax table).

**See Also:** [`NewParserArchitecture`](#newparserarchitecture)

---

### TableActions
**Usage:** `Actions Table`

Pointer table accessible via ACTIONS holding packed addresses of verb action routines indexed by ACTION.

**See Also:** [`ResActions`](./reserved-symbols.md#resactions)

---

### TablePreactions
**Usage:** `Preactions Table`

Pointer table accessible via PREACTIONS holding packed addresses of verb preaction routines indexed by ACTION.

**See Also:** [`ResPreactions`](./reserved-symbols.md#respreactions)

---

### TablePrepositions
**Usage:** `Prepositions Table`

Lookup table accessible via PREPOSITIONS mapping vocabulary addresses to preposition numbers (4 bytes per entry, or 3 bytes when COMPACT-VOCABULARY? is set).

**See Also:** [`ResPrepositions`](./reserved-symbols.md#resprepositions), [`VarCompactVocabulary`](#varcompactvocabulary)

---

### TableSyntax
**Usage:** `Syntax Table`

Table of verb syntax lines (8 bytes per line by default: NOBJ, PREP1, PREP2, FIND1, FIND2, OPTS1, OPTS2, ACTION; or 2/4/7 bytes when COMPACT-SYNTAXES? is set). Each verb defines an ST?<VERB> constant.

**See Also:** [`VarCompactSyntaxes`](#varcompactsyntaxes)

---

### TableVerbs
**Usage:** `Verbs Table`

Pointer table accessible via VERBS mapping verb numbers (starting at 255 downwards) to the start of each verb's syntax lines.

**See Also:** [`ResVerbs`](./reserved-symbols.md#resverbs)

---

### TableVocabulary
**Usage:** `Vocabulary Table`

Dictionary table located at header VOCAB: break characters, entry count, and 7-byte (V1-3) or 9-byte (V4+) entries containing Z-characters plus PoS, V1, and V2 bytes. Each word defines a W?<WORD> constant.

**See Also:** [`VarCompactVocabulary`](#varcompactvocabulary)

---

### TableWordFlagTable
**Usage:** `WORD-FLAG-TABLE`

GVAL table created when WORD-FLAGS-IN-TABLE is true, storing pairs of vocabulary word pointers and word flags (FIRST-PERSON, PLURAL-FLAG, SECOND-PERSON, THIRD-PERSON, PRESENT-TENSE, PAST-TENSE, FUTURE-TENSE, POSSESSIVE, THING-PNF, DONT-ORPHAN, DEFAULT-OBJECT).

**See Also:** [`FlagWordFlagsInTable`](#flagwordflagsintable), [`NewParserArchitecture`](#newparserarchitecture), [`NewParserWordFlags`](#version-6-new-parser-word-flags)

---

### VarClassified
**Usage:** `CLASSIFIED`

**Alternative Usage:** `CLASSIFICATIONS`

User-provided global LIST required by the Version 6 new parser mapping part-of-speech atoms (such as ADJ, BUZZ, DIR, NOUN, PREP, VERB) to their numeric classification values for GET-CLASSIFICATION.

**See Also:** [`FnGetClassification`](#fngetclassification), [`NewParserArchitecture`](#newparserarchitecture), [`NewParserPartsOfSpeech`](#version-6-new-parser-parts-of-speech)

---

### VarCompactSyntaxes
**Usage:** `COMPACT-SYNTAXES?`

Global flag enabling variable-length compact syntax table entries (2, 4, or 7 bytes depending on NOBJ).

**See Also:** [`TableSyntax`](#tablesyntax)

---

### VarCompactVocabulary
**Usage:** `COMPACT-VOCABULARY?`

Global flag that removes extra byte V2 from vocabulary entries (shrinking preposition table entries to 3 bytes) and frees nouns, buzzwords, and prepositions from the part-of-speech limit.

**See Also:** [`TablePrepositions`](#tableprepositions), [`TableVocabulary`](#tablevocabulary)

---

### VarNewVoc
**Usage:** `NEW-VOC?`

Global flag that frees nouns from the standard 2-part-of-speech limit so a word can simultaneously be an adjective, noun, and verb.

---