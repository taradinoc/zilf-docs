# Title: ZILF Ontology Conversion Python Script
# Author: Robert Gervais (kaoticgreen)
# Description: This script converts the ZILF ontology to documentation markdown files.
# Dependencies: rdflib
# Script usage: python ontology-conversion.py
# Questions: Please join the ZILF Community Discord server if there are questions about the docs.

import re
from pathlib import Path
from rdflib import Graph, Namespace, SKOS

# --- Configuration ---
SCRIPT_DIR = Path(__file__).parent
ONTOLOGY_FILE = SCRIPT_DIR.parent.parent / "zilf-ontology" / "ZILF_Ontology.ttl"
OUTPUT_DIR = SCRIPT_DIR.parent

# Define Namespace
ZILF = Namespace("http://example.org/zilf/")


def load_ontology():
    """Parses the Turtle file."""
    print(f"Loading ontology from: {ONTOLOGY_FILE}")
    g = Graph()
    g.parse(ONTOLOGY_FILE, format="ttl")
    return g


def get_literal(graph, subject, predicate):
    """Helper to get a single literal value as string."""
    val = graph.value(subject, predicate)
    return str(val) if val is not None else None


def get_literals(graph, subject, predicate):
    """Helper to get a deterministically sorted list of literal values."""
    return sorted(str(v) for v in graph.objects(subject, predicate))


def get_local_name(uri):
    """Extracts the local name from a ZILF URI."""
    return str(uri).split("/")[-1]


def get_related_uris(graph, subject, predicate):
    """Returns target URIs deterministically sorted by local name."""
    targets = list(set(graph.objects(subject, predicate)))
    targets.sort(key=get_local_name)
    return targets


def github_slug(heading_text):
    """Converts a Markdown heading into a GitHub-flavored Markdown anchor slug."""
    slug = heading_text.strip().lower()
    slug = re.sub(r"[^a-z0-9 _-]", "", slug)
    slug = slug.replace(" ", "-")
    return slug


def build_link_map(g):
    """Maps every concept and section container URI to its list of (filename, anchor) targets."""
    link_map = {}

    def register(uri, filename, anchor):
        link_map.setdefault(uri, [])
        entry = (filename, anchor)
        if entry not in link_map[uri]:
            link_map[uri].append(entry)

    # Register top-level pages and sub-containers
    container_targets = {
        ZILF.LanguageFundamentals: ("language-fundamentals.md", ""),
        ZILF.DataTypes: ("language-fundamentals.md", github_slug("Data Types")),
        ZILF.LexicalAndEvaluationRules: ("language-fundamentals.md", github_slug("Lexical and Evaluation Rules")),
        ZILF.CoreFunctions: ("core-functions.md", ""),
        ZILF.ZCodeBuiltIns: ("z-code-built-ins.md", ""),
        ZILF.ObjectSystem: ("object-system.md", ""),
        ZILF.ObjectProperties: ("object-system.md", github_slug("Object Properties")),
        ZILF.PropFlags: ("object-system.md", github_slug("Flags")),
        ZILF.SpecialLocations: ("object-system.md", github_slug("Special Object Locations")),
        ZILF.ActionArguments: ("object-system.md", github_slug("Room & Description Action Arguments")),
        ZILF.ParserSystem: ("parser-system.md", ""),
        ZILF.SyntaxFlags: ("parser-system.md", github_slug("Syntax Search & Scope Flags")),
        ZILF.PartOfSpeechConstants: ("parser-system.md", github_slug("Part-of-Speech Constants (P1?* & PS?*)")),
        ZILF.NewParserPartsOfSpeech: ("parser-system.md", github_slug("Version 6 New Parser Parts of Speech")),
        ZILF.NewParserWordFlags: ("parser-system.md", github_slug("Version 6 New Parser Word Flags")),
        ZILF.ParserTables: ("parser-system.md", github_slug("Appendix D: Internal Parser Tables & New Parser")),
        ZILF.ZMachineOpcodes: ("z-machine-opcodes.md", ""),
        ZILF.HeaderFields: ("header-fields.md", ""),
        ZILF.OrdinaryHeaderFields: ("header-fields.md", github_slug("Ordinary Header Fields")),
        ZILF.ExtendedHeaderFields: ("header-fields.md", github_slug("Extended Header Fields")),
        ZILF.ReservedSymbols: ("reserved-symbols.md", ""),
    }

    for uri, (fname, anchor) in container_targets.items():
        register(uri, fname, anchor)

    # Register individual concepts in canonical page order
    page_groups = [
        ("language-fundamentals.md", get_sorted_children(g, ZILF.DataTypes)),
        ("language-fundamentals.md", get_sorted_children(g, ZILF.LexicalAndEvaluationRules)),
        ("core-functions.md", get_sorted_children(g, ZILF.CoreFunctions)),
        ("z-code-built-ins.md", get_sorted_children(g, ZILF.ZCodeBuiltIns)),
        ("object-system.md", get_sorted_children(
            g, ZILF.ObjectSystem, exclude=[ZILF.ObjectProperties, ZILF.SpecialLocations, ZILF.ActionArguments]
        )),
        ("object-system.md", get_sorted_children(g, ZILF.ObjectProperties, exclude=[ZILF.PropFlags])),
        ("object-system.md", get_sorted_children(g, ZILF.PropFlags)),
        ("object-system.md", get_sorted_children(g, ZILF.SpecialLocations)),
        ("object-system.md", get_sorted_children(g, ZILF.ActionArguments)),
        ("parser-system.md", get_sorted_children(
            g,
            ZILF.ParserSystem,
            exclude=[
                ZILF.SyntaxFlags,
                ZILF.PartOfSpeechConstants,
                ZILF.NewParserPartsOfSpeech,
                ZILF.NewParserWordFlags,
                ZILF.ParserTables,
            ],
        )),
        ("parser-system.md", get_sorted_children(g, ZILF.SyntaxFlags)),
        ("parser-system.md", get_sorted_children(g, ZILF.PartOfSpeechConstants)),
        ("parser-system.md", get_sorted_children(g, ZILF.NewParserPartsOfSpeech)),
        ("parser-system.md", get_sorted_children(g, ZILF.NewParserWordFlags)),
        ("parser-system.md", get_sorted_children(g, ZILF.ParserTables)),
        ("z-machine-opcodes.md", get_sorted_children(g, ZILF.ZMachineOpcodes)),
        ("header-fields.md", get_sorted_children(g, ZILF.OrdinaryHeaderFields)),
        ("header-fields.md", get_sorted_children(g, ZILF.ExtendedHeaderFields)),
        ("reserved-symbols.md", get_sorted_children(g, ZILF.ReservedSymbols)),
    ]

    for fname, subjects in page_groups:
        for subj in subjects:
            register(subj, fname, github_slug(get_local_name(subj)))

    return link_map


def format_concept_link(uri, current_file, link_map):
    """Formats a concept URI as a clickable Markdown link, preferring same-page anchors."""
    name = get_local_name(uri)
    targets = link_map.get(uri)
    if not targets:
        return f"`{name}`"

    # Prefer an anchor on the current page if the concept is listed here
    for fname, anchor in targets:
        if fname == current_file:
            if anchor:
                return f"[`{name}`](#{anchor})"
            return f"[`{name}`](./{fname})"

    # Otherwise link to the primary page for the concept
    fname, anchor = targets[0]
    if anchor:
        return f"[`{name}`](./{fname}#{anchor})"
    return f"[`{name}`](./{fname})"


def format_example(example_str):
    """Formats ZIL examples, rendering embedded Markdown tables outside ```zil fences."""
    if not example_str:
        return ""

    raw_lines = example_str.splitlines()
    blocks = []
    current_lines = []
    current_is_table = None

    for line in raw_lines:
        is_table_line = line.lstrip().startswith("|")
        if current_is_table is None:
            current_is_table = is_table_line
            current_lines.append(line)
        elif is_table_line == current_is_table:
            current_lines.append(line)
        else:
            blocks.append((current_is_table, current_lines))
            current_is_table = is_table_line
            current_lines = [line]

    if current_lines:
        blocks.append((current_is_table, current_lines))

    rendered = []
    for is_table, block_lines in blocks:
        while block_lines and not block_lines[0].strip():
            block_lines.pop(0)
        while block_lines and not block_lines[-1].strip():
            block_lines.pop()
        if not block_lines:
            continue

        segment = "\n".join(block_lines)
        if is_table:
            rendered.append(segment)
        else:
            rendered.append(f"```zil\n{segment}\n```")

    return "\n\n".join(rendered)


def format_inline_usage(usage_str):
    """Formats single or multi-line usage strings safely for inline backticks.

    Preserves wrapped single signatures (such as SYNTAX) as one inline span,
    while separating distinct multi-line syntaxes with ' | ' and trimming
    trailing commas.
    """
    lines = [line.strip() for line in usage_str.splitlines() if line.strip()]
    if not lines:
        return ""
    if len(lines) == 1:
        return f"`{lines[0].rstrip(',')}`"

    # Detect a single wrapped <...> signature across multiple lines
    if lines[0].startswith("<") and ">" not in lines[0]:
        collapsed = " ".join(lines)
        return f"`{collapsed}`"

    # Otherwise treat each line as a distinct syntax variant
    cleaned = [line.rstrip(",").strip() for line in lines]
    return " | ".join(f"`{line}`" for line in cleaned if line)


def format_blockquote(prefix, text):
    """Formats single or multi-line notes as a valid Markdown blockquote."""
    if not text:
        return ""
    cleaned = text.strip()
    if "Note:" in prefix:
        cleaned = re.sub(r"^Note:\s*", "", cleaned, flags=re.IGNORECASE)
    raw_lines = cleaned.splitlines()
    if not raw_lines:
        return ""
    formatted = [f"> {prefix} {raw_lines[0]}"]
    for line in raw_lines[1:]:
        formatted.append(f"> {line}" if line.strip() else ">")
    return "\n".join(formatted)


def format_zmachine_version(g, subj):
    """Builds a uniform, human-readable Z-machine version string from ontology properties."""
    version_range = get_literal(g, subj, ZILF.zMachineVersionRange)
    if version_range:
        vr = version_range.strip()
        # Normalize bare shorthand ranges for uniform phrasing across all pages
        if re.fullmatch(r"\d+\+", vr):
            return "All versions (1+)" if vr == "1+" else f"Versions {vr}"
        if re.fullmatch(r"\d+-\d+", vr):
            return f"Versions {vr}"
        m_only = re.fullmatch(r"(\d+)\s+only", vr, flags=re.IGNORECASE)
        if m_only:
            return f"Version {m_only.group(1)} only"
        return vr

    min_v = get_literal(g, subj, ZILF.minZMachineVersion)
    max_v = get_literal(g, subj, ZILF.maxZMachineVersion)

    if min_v and max_v:
        return f"Version {min_v} only" if min_v == max_v else f"Versions {min_v}-{max_v}"
    if min_v:
        return "All versions (1+)" if min_v == "1" else f"Versions {min_v}+"
    if max_v:
        return f"Up to Version {max_v}"
    return None


def write_file(filename, content):
    """Writes content to the output directory."""
    out_path = OUTPUT_DIR / filename
    print(f"Writing ZILF: {out_path}")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)


def get_sorted_children(g, parent, exclude=None):
    """Returns sorted subjects with skos:broader pointing to parent, excluding sub-containers."""
    exclude_set = set(exclude) if exclude else set()
    subjects = [s for s in g.subjects(SKOS.broader, parent) if s not in exclude_set]
    subjects.sort(key=get_local_name)
    return subjects


def append_concept_documentation(g, subj, lines, current_file, link_map):
    """Helper to append standard and extended OWL/SKOS documentation fields."""
    name = get_local_name(subj)
    usage = get_literal(g, subj, SKOS.prefLabel)
    alt_usages = get_literals(g, subj, SKOS.altLabel)

    definition = get_literal(g, subj, SKOS.definition)
    note = get_literal(g, subj, SKOS.editorialNote)
    history = get_literal(g, subj, SKOS.historyNote)

    version_str = format_zmachine_version(g, subj)
    header_offset = get_literal(g, subj, ZILF.headerOffset)
    access_mode = get_literal(g, subj, ZILF.accessMode)
    zapf_syntax = get_literal(g, subj, ZILF.zapfSyntax)
    inform_syntax = get_literal(g, subj, ZILF.informSyntax)
    zilf_ignored = get_literal(g, subj, ZILF.zilfIgnored)
    alias_uris = get_related_uris(g, subj, ZILF.aliasOf)
    alias_set = set(alias_uris)
    related_uris = [u for u in get_related_uris(g, subj, SKOS.related) if u not in alias_set]

    lines.append(f"\n### {name}")

    # Standard Usage
    if usage:
        lines.append(f"**Usage:** {format_inline_usage(usage)}\n")

    # Alternative Usage (supports multiple skos:altLabel triples)
    if alt_usages:
        formatted_alts = " | ".join(format_inline_usage(a) for a in alt_usages)
        lines.append(f"**Alternative Usage:** {formatted_alts}\n")

    # Structured Metadata
    if version_str:
        lines.append(f"**Z-Machine Version:** {version_str}\n")

    if header_offset or access_mode:
        hdr_parts = []
        if header_offset:
            hdr_parts.append(f"**Header Offset:** `{header_offset}`")
        if access_mode:
            hdr_parts.append(f"**Access Mode:** `{access_mode}`")
        lines.append(" | ".join(hdr_parts) + "\n")

    if zapf_syntax or inform_syntax:
        asm_parts = []
        if zapf_syntax:
            asm_parts.append(f"ZAPF `{zapf_syntax}`")
        if inform_syntax:
            asm_parts.append(f"Inform `{inform_syntax}`")
        lines.append(f"**Assembly Syntax:** {', '.join(asm_parts)}\n")

    if zilf_ignored and zilf_ignored.lower() == "true":
        lines.append(
            "**Compatibility:** Ignored by ZILF (recognized for legacy Infocom/MDL compatibility only)\n"
        )

    if alias_uris:
        alias_links = ", ".join(format_concept_link(u, current_file, link_map) for u in alias_uris)
        lines.append(f"**Alias of:** {alias_links}\n")

    if definition:
        lines.append(f"{definition}\n")

    if note:
        lines.append(f"{format_blockquote('**Note:**', note)}\n")

    # Avoid duplicating historyNote when it only repeats ZAPF/Inform syntax already rendered above
    if history:
        is_redundant_asm = (
            (zapf_syntax or inform_syntax)
            and re.fullmatch(
                r"Zapf syntax:\s*[^,]+,\s*Inform syntax:\s*.+", history.strip()
            )
        )
        if not is_redundant_asm:
            lines.append(f"**History:** {history}\n")

    if related_uris:
        related_links = ", ".join(format_concept_link(u, current_file, link_map) for u in related_uris)
        lines.append(f"**See Also:** {related_links}\n")

    lines.append("---")


def generate_index_md():
    """Writes the landing page (index.md) covering all top concepts in ZILF_Scheme."""
    content = """# ZILF Language Reference
**Scheme:** ZILF Reference Scheme

Welcome to the ZILF Reference Guide. Select a concept below to view detailed documentation.

| Concept | Description |
| :--- | :--- |
| **[Language Fundamentals](./language-fundamentals.md)** | Primitive/derived data types (`ATOM`, `FIX`, `LIST`, `TABLE`) and lexical/evaluation rules (`%`, `%%`, `OBLIST`s, segments). |
| **[Core Functions](./core-functions.md)** | Fundamental MDL built-in functions and ZIL library functions (`EVAL`, `ROUTINE`, `DEFSTRUCT`). |
| **[Z-Code Built-ins](./z-code-built-ins.md)** | Z-machine instructions used inside `ROUTINE` (`POP`, `TELL`, `DO`). |
| **[Object System](./object-system.md)** | Entities (`OBJECT`, `ROOM`), properties (`DESC`, `SYNONYM`), state flags (`LIGHTBIT`, `OPENBIT`, `TAKEBIT`), special locations, and action arguments. |
| **[Parser System](./parser-system.md)** | Directives for vocabulary/syntax (`VOC`, `SYNTAX`, `SYNONYM`), search flags (`HAVE`, `TAKE`), part-of-speech constants (`P1?*`, `PS?*`), Version 6 new-parser parts of speech & word flags, and Appendix D internal parser tables. |
| **[Z-Machine OP-Codes](./z-machine-opcodes.md)** | Appendix A: Low-level Z-machine opcodes without direct ZIL equivalents (`CALL`, `ICALL`, `JUMP`). |
| **[Z-Machine Header Fields](./header-fields.md)** | Appendix B: Ordinary and extended Z-machine header `field-spec` symbols for `LOWCORE` and `LOWCORE-TABLE`. |
| **[Reserved Symbols](./reserved-symbols.md)** | Appendix C: Compiler-reserved constants, globals, locals, and flags (`REDEFINE`, `NEW-PARSER?`, `DO-FUNNY-RETURNS?`). |

---

## Coding Cookbook
For practical implementation patterns, consult the cookbook:
* **[View the Cookbook](./cookbook.md)** – A collection of code examples extracted directly from the ZILF ontology.

Copyright (C) 2026 ZILF Contributors. Permission is granted to copy, distribute and/or modify this document under
the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software
Foundation; with no Invariant Sections, no Front-Cover Texts, and no Back-Cover Texts. A copy of the license is
included in the section entitled "GNU Free Documentation License".
"""
    write_file("index.md", content)


def generate_language_fundamentals(g, link_map):
    """Generates language-fundamentals.md (DataTypes and LexicalAndEvaluationRules)."""
    filename = "language-fundamentals.md"
    lines = [
        "[← Back to Main Index](./index.md)",
        "",
        "# Language Fundamentals",
        "",
        get_literal(g, ZILF.LanguageFundamentals, SKOS.definition) or "",
        "",
        "---",
    ]

    # 1. Data Types
    data_types = get_sorted_children(g, ZILF.DataTypes)
    if data_types:
        lines.append("\n## Data Types")
        dt_def = get_literal(g, ZILF.DataTypes, SKOS.definition)
        if dt_def:
            lines.append(f"*{dt_def}*")
        for dt in data_types:
            append_concept_documentation(g, dt, lines, filename, link_map)

    # 2. Lexical and Evaluation Rules
    lex_rules = get_sorted_children(g, ZILF.LexicalAndEvaluationRules)
    if lex_rules:
        lines.append("\n## Lexical and Evaluation Rules")
        lr_def = get_literal(g, ZILF.LexicalAndEvaluationRules, SKOS.definition)
        if lr_def:
            lines.append(f"*{lr_def}*")
        for lr in lex_rules:
            append_concept_documentation(g, lr, lines, filename, link_map)

    write_file(filename, "\n".join(lines))


def generate_core_functions(g, link_map):
    """Generates core-functions.md."""
    filename = "core-functions.md"
    lines = ["[← Back to Main Index](./index.md)", "", "# Core Functions", "---"]
    for subj in get_sorted_children(g, ZILF.CoreFunctions):
        append_concept_documentation(g, subj, lines, filename, link_map)

    write_file(filename, "\n".join(lines))


def generate_z_code_built_ins(g, link_map):
    """Generates z-code-built-ins.md for ROUTINE instructions."""
    filename = "z-code-built-ins.md"
    lines = ["[← Back to Main Index](./index.md)", "", "# Z-Code Built-ins", "---"]
    for subj in get_sorted_children(g, ZILF.ZCodeBuiltIns):
        append_concept_documentation(g, subj, lines, filename, link_map)

    write_file(filename, "\n".join(lines))


def generate_object_system(g, link_map):
    """Generates object-system.md."""
    filename = "object-system.md"
    lines = [
        "[← Back to Main Index](./index.md)",
        "",
        "# Object System",
        "**Parent Concept:** Object System",
        "",
        "Entities (`OBJECT`, `ROOM`), properties (`DESC`, `SYNONYM`), state flags (`LIGHTBIT`, `OPENBIT`, `TAKEBIT`), special locations, and action arguments.",
        "",
        "---",
    ]

    # 1. Base Entities (OBJECT, ROOM)
    for ent in get_sorted_children(
        g,
        ZILF.ObjectSystem,
        exclude=[ZILF.ObjectProperties, ZILF.SpecialLocations, ZILF.ActionArguments],
    ):
        append_concept_documentation(g, ent, lines, filename, link_map)

    # 2. Properties
    lines.append("\n## Object Properties")
    for p in get_sorted_children(g, ZILF.ObjectProperties, exclude=[ZILF.PropFlags]):
        append_concept_documentation(g, p, lines, filename, link_map)

    # 3. Flags
    lines.append("\n## Flags")
    flags_def = get_literal(g, ZILF.PropFlags, SKOS.definition)
    if flags_def:
        lines.append(f"*{flags_def}*")
    for f in get_sorted_children(g, ZILF.PropFlags):
        append_concept_documentation(g, f, lines, filename, link_map)

    # 4. Special Object Locations
    special_locs = get_sorted_children(g, ZILF.SpecialLocations)
    if special_locs:
        lines.append("\n## Special Object Locations")
        sl_def = get_literal(g, ZILF.SpecialLocations, SKOS.definition)
        if sl_def:
            lines.append(f"*{sl_def}*")
        for loc in special_locs:
            append_concept_documentation(g, loc, lines, filename, link_map)

    # 5. Room & Description Action Arguments
    action_args = get_sorted_children(g, ZILF.ActionArguments)
    if action_args:
        lines.append("\n## Room & Description Action Arguments")
        aa_def = get_literal(g, ZILF.ActionArguments, SKOS.definition)
        if aa_def:
            lines.append(f"*{aa_def}*")
        for arg in action_args:
            append_concept_documentation(g, arg, lines, filename, link_map)

    write_file(filename, "\n".join(lines))


def generate_parser_system(g, link_map):
    """Generates parser-system.md including SyntaxFlags, PartOfSpeechConstants,
    Version 6 New Parser Parts of Speech & Word Flags, and Appendix D ParserTables.
    """
    filename = "parser-system.md"
    lines = ["[← Back to Main Index](./index.md)", "", "# Parser System", "---"]

    # 1. Parser Directives (ADD-WORD, BUZZ, DIRECTIONS, SYNONYM, SYNTAX, VOC, etc.)
    for c in get_sorted_children(
        g,
        ZILF.ParserSystem,
        exclude=[
            ZILF.SyntaxFlags,
            ZILF.PartOfSpeechConstants,
            ZILF.NewParserPartsOfSpeech,
            ZILF.NewParserWordFlags,
            ZILF.ParserTables,
        ],
    ):
        append_concept_documentation(g, c, lines, filename, link_map)

    # 2. Syntax Search & Scope Flags (Classic + Version 6 New Parser)
    syntax_flags = get_sorted_children(g, ZILF.SyntaxFlags)
    if syntax_flags:
        lines.append("\n## Syntax Search & Scope Flags")
        sf_def = get_literal(g, ZILF.SyntaxFlags, SKOS.definition)
        if sf_def:
            lines.append(f"*{sf_def}*")
        for sf in syntax_flags:
            append_concept_documentation(g, sf, lines, filename, link_map)

    # 3. Part-of-Speech Constants (P1?* & PS?*)
    pos_consts = get_sorted_children(g, ZILF.PartOfSpeechConstants)
    if pos_consts:
        lines.append("\n## Part-of-Speech Constants (P1?* & PS?*)")
        pos_def = get_literal(g, ZILF.PartOfSpeechConstants, SKOS.definition)
        if pos_def:
            lines.append(f"*{pos_def}*")
        for pc in pos_consts:
            append_concept_documentation(g, pc, lines, filename, link_map)

    # 4. Version 6 New Parser Parts of Speech
    np_pos = get_sorted_children(g, ZILF.NewParserPartsOfSpeech)
    if np_pos:
        lines.append("\n## Version 6 New Parser Parts of Speech")
        np_pos_def = get_literal(g, ZILF.NewParserPartsOfSpeech, SKOS.definition)
        if np_pos_def:
            lines.append(f"*{np_pos_def}*")
        for pos in np_pos:
            append_concept_documentation(g, pos, lines, filename, link_map)

    # 5. Version 6 New Parser Word Flags
    np_wflags = get_sorted_children(g, ZILF.NewParserWordFlags)
    if np_wflags:
        lines.append("\n## Version 6 New Parser Word Flags")
        np_wf_def = get_literal(g, ZILF.NewParserWordFlags, SKOS.definition)
        if np_wf_def:
            lines.append(f"*{np_wf_def}*")
        for wf in np_wflags:
            append_concept_documentation(g, wf, lines, filename, link_map)

    # 6. Appendix D: Internal Parser Tables & New Parser
    parser_tables = get_sorted_children(g, ZILF.ParserTables)
    if parser_tables:
        lines.append("\n## Appendix D: Internal Parser Tables & New Parser")
        pt_def = get_literal(g, ZILF.ParserTables, SKOS.definition)
        if pt_def:
            lines.append(f"*{pt_def}*")
        for pt in parser_tables:
            append_concept_documentation(g, pt, lines, filename, link_map)

    write_file(filename, "\n".join(lines))


def generate_z_machine_opcodes(g, link_map):
    """Generates z-machine-opcodes.md (Appendix A)."""
    filename = "z-machine-opcodes.md"
    lines = [
        "[← Back to Main Index](./index.md)",
        "",
        "# Appendix A: Other Z-Machine OP-Codes",
        "",
        get_literal(g, ZILF.ZMachineOpcodes, SKOS.definition) or "",
        "",
        "---",
    ]
    for op in get_sorted_children(g, ZILF.ZMachineOpcodes):
        append_concept_documentation(g, op, lines, filename, link_map)

    write_file(filename, "\n".join(lines))


def generate_header_fields(g, link_map):
    """Generates header-fields.md (Appendix B: Ordinary & Extended Header Fields)."""
    filename = "header-fields.md"
    lines = [
        "[← Back to Main Index](./index.md)",
        "",
        "# Appendix B: Z-Machine Header Fields",
        "",
        get_literal(g, ZILF.HeaderFields, SKOS.definition) or "",
        "",
        "---",
    ]

    # 1. Ordinary Header Fields
    ordinary = get_sorted_children(g, ZILF.OrdinaryHeaderFields)
    if ordinary:
        lines.append("\n## Ordinary Header Fields")
        ord_def = get_literal(g, ZILF.OrdinaryHeaderFields, SKOS.definition)
        if ord_def:
            lines.append(f"*{ord_def}*")
        for field in ordinary:
            append_concept_documentation(g, field, lines, filename, link_map)

    # 2. Extended Header Fields
    extended = get_sorted_children(g, ZILF.ExtendedHeaderFields)
    if extended:
        lines.append("\n## Extended Header Fields")
        ext_def = get_literal(g, ZILF.ExtendedHeaderFields, SKOS.definition)
        if ext_def:
            lines.append(f"*{ext_def}*")
        for field in extended:
            append_concept_documentation(g, field, lines, filename, link_map)

    write_file(filename, "\n".join(lines))


def generate_reserved_symbols(g, link_map):
    """Generates reserved-symbols.md (Appendix C)."""
    filename = "reserved-symbols.md"
    lines = [
        "[← Back to Main Index](./index.md)",
        "",
        "# Appendix C: Reserved Constants, Globals & Locals",
        "",
        get_literal(g, ZILF.ReservedSymbols, SKOS.definition) or "",
        "",
        "---",
    ]
    for sym in get_sorted_children(g, ZILF.ReservedSymbols):
        append_concept_documentation(g, sym, lines, filename, link_map)

    write_file(filename, "\n".join(lines))


def generate_cookbook(g):
    """Generates cookbook.md by pulling all skos:example entries and grouping by category."""
    lines = ["[← Back to Main Index](./index.md)", "", "# ZILF Cookbook", "---"]

    # Collect Language Fundamentals subjects
    fundamentals_subjects = list(g.subjects(SKOS.broader, ZILF.DataTypes))
    fundamentals_subjects.extend(g.subjects(SKOS.broader, ZILF.LexicalAndEvaluationRules))

    # Collect Parser System subjects (including all Version 6 sub-containers & Appendix D)
    parser_subjects = list(g.subjects(SKOS.broader, ZILF.ParserSystem))
    parser_subjects.extend(g.subjects(SKOS.broader, ZILF.SyntaxFlags))
    parser_subjects.extend(g.subjects(SKOS.broader, ZILF.PartOfSpeechConstants))
    parser_subjects.extend(g.subjects(SKOS.broader, ZILF.NewParserPartsOfSpeech))
    parser_subjects.extend(g.subjects(SKOS.broader, ZILF.NewParserWordFlags))
    parser_subjects.extend(g.subjects(SKOS.broader, ZILF.ParserTables))

    # Collect Object System subjects (Entities, Properties, Flags, SpecialLocations, ActionArguments)
    object_system_subjects = list(g.subjects(SKOS.broader, ZILF.ObjectSystem))
    object_system_subjects.extend(g.subjects(SKOS.broader, ZILF.ObjectProperties))
    object_system_subjects.extend(g.subjects(SKOS.broader, ZILF.PropFlags))
    object_system_subjects.extend(g.subjects(SKOS.broader, ZILF.SpecialLocations))
    object_system_subjects.extend(g.subjects(SKOS.broader, ZILF.ActionArguments))

    # Collect Header Fields subjects
    header_subjects = list(g.subjects(SKOS.broader, ZILF.OrdinaryHeaderFields))
    header_subjects.extend(g.subjects(SKOS.broader, ZILF.ExtendedHeaderFields))

    categories = {
        "Language Fundamentals": fundamentals_subjects,
        "Core Functions": list(g.subjects(SKOS.broader, ZILF.CoreFunctions)),
        "Z-Code Built-ins": list(g.subjects(SKOS.broader, ZILF.ZCodeBuiltIns)),
        "Parser System": parser_subjects,
        "Object System": object_system_subjects,
        "Z-Machine OP-Codes": list(g.subjects(SKOS.broader, ZILF.ZMachineOpcodes)),
        "Z-Machine Header Fields": header_subjects,
        "Reserved Symbols": list(g.subjects(SKOS.broader, ZILF.ReservedSymbols)),
    }

    processed_subjects = set()

    for cat_name, subjects in categories.items():
        subjects_with_examples = [s for s in set(subjects) if (s, SKOS.example, None) in g]

        if subjects_with_examples:
            lines.append(f"\n## {cat_name}")
            subjects_with_examples.sort(key=get_local_name)

            for subj in subjects_with_examples:
                processed_subjects.add(subj)
                name = get_local_name(subj)
                examples = get_literals(g, subj, SKOS.example)

                if examples:
                    lines.append(f"\n### {name}")
                    for ex in examples:
                        lines.append(format_example(ex))
                    lines.append("")

    all_example_subjects = set(g.subjects(SKOS.example, None))
    uncategorized = list(all_example_subjects - processed_subjects)

    if uncategorized:
        lines.append("\n## Uncategorized Examples")
        uncategorized.sort(key=get_local_name)
        for subj in uncategorized:
            name = get_local_name(subj)
            examples = get_literals(g, subj, SKOS.example)
            if examples:
                lines.append(f"\n### {name}")
                for ex in examples:
                    lines.append(format_example(ex))
                lines.append("")

    write_file("cookbook.md", "\n".join(lines))


def main():
    if not ONTOLOGY_FILE.exists():
        print(f"Error: ZILF ontology file not found at {ONTOLOGY_FILE}")
        return

    g = load_ontology()
    link_map = build_link_map(g)
    generate_index_md()
    generate_language_fundamentals(g, link_map)
    generate_core_functions(g, link_map)
    generate_z_code_built_ins(g, link_map)
    generate_object_system(g, link_map)
    generate_parser_system(g, link_map)
    generate_z_machine_opcodes(g, link_map)
    generate_header_fields(g, link_map)
    generate_reserved_symbols(g, link_map)
    generate_cookbook(g)
    print("\nZILF documentation generation complete!")


if __name__ == "__main__":
    main()
