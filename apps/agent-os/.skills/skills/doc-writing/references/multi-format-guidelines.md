# Multi-Format Guidelines (.md, .pdf, .docx, .txt)

How to author technical documents in Markdown as the Single Source of Truth (SSOT) and export or adapt them cleanly to PDF, Word (.docx), and Plain Text (.txt) with zero visual degradation.

---

## 1. The Single Source of Truth (SSOT) Principle

Always write the master document in **GitHub-Flavored Markdown (`.md`)**. 

Markdown is:
- **Diffable**: Track changes in git with surgical granularity.
- **Agent-Readable**: LLMs can parse, grep, and modify markdown with 100% fidelity.
- **Universal Target**: Compiles cleanly into PDF, DOCX, HTML, EPUB, or slide decks via Pandoc, Marp, Weasyprint, or Typst.

```text
┌────────────────────────────────────────────────────────┐
│             Markdown Master Document (.md)             │
│   - Standard YAML Frontmatter                          │
│   - Mermaid & ASCII Visuals                            │
│   - GFM Alerts & Tables                                │
└───────────┬───────────────────┬──────────────────┬─────┘
            │                   │                  │
            ▼                   ▼                  ▼
┌───────────────────┐ ┌───────────────────┐ ┌───────────────────┐
│     PDF Export    │ │    DOCX Export    │ │ Plain Text (.txt) │
│ - Page breaks     │ │ - Word styles     │ │ - ASCII art       │
│ - Vector SVGs     │ │ - Native tables   │ │ - Clean wrapping  │
└───────────────────┘ └───────────────────┘ └───────────────────┘
```

---

## 2. Authoring for PDF Export

When writing a document intended to be compiled or printed as a PDF:

### A. Intentional Page Breaks
Insert explicit page breaks before major chapters or executive summaries:

```html
<div style="page-break-after: always;"></div>
```

### B. Print-Friendly Color Contrast
- Avoid ultra-dark backgrounds or low-contrast gray text (`#71717a`) that wash out when printed.
- Use high-contrast foregrounds (`#09090b` on `#ffffff`).

### C. Frontmatter Cover Page Transformation
When compiling to PDF, convert YAML frontmatter into a clean cover header block:

```markdown
# Example Financial Core Architecture
**Author**: Sully (Lead Systems Architect) | **Date**: 2026-09-23 | **Status**: Approved
*Category*: Architecture Specification | *Audience*: Core Platform Engineers

---
```

### D. Mermaid to Vector SVG
Ensure PDF compilation tools (e.g., `@mermaid-js/mermaid-cli` or Pandoc PDF engines) render Mermaid diagrams as scalable vector SVGs rather than low-resolution rasterized PNGs.

---

## 3. Authoring for Microsoft Word (`.docx`) Export

When exporting to Word documents via Pandoc or office converters:

### A. Pandoc Compilation Recipe
```bash
pandoc input.md \
  --from=gfm \
  --to=docx \
  --output=output.docx \
  --toc \
  --toc-depth=3 \
  --highlight-style=tango
```

### B. Table Formatting Constraints in Word
- Always specify column headers and alignments (`:---`, `:---:`). Word uses these to construct native table cell styles.
- Keep table widths within 4–6 columns so they fit within standard Letter / A4 portrait page margins without text truncation.

### C. GFM Alerts in Word
Pandoc translates GitHub alerts into blockquotes. For custom styling in corporate Word templates:
- Use a `--reference-doc=custom-template.docx` to map blockquotes to a styled left-bordered callout box.

---

## 4. Graceful Degradation to Plain Text (`.txt`)

When a document must be stored or viewed as a `.txt` file (e.g., terminal output, release notes, or raw email dispatches):

### A. Diagram Swapping (Mermaid ➔ ASCII)
Replace ````mermaid ```` blocks with **Unicode / ASCII Box Art** so the diagram remains immediately visual even in Notepad or a bash terminal:

```text
[Client] ──(HTTPS)──► [Edge Gateway] ──► [PostgreSQL]
```

### B. Frontmatter Preservation
Keep the YAML frontmatter intact. Plain text parsers and grep tools can read YAML headers seamlessly.

### C. Line Wrapping
Maintain clean line lengths between 80 and 100 characters to prevent erratic terminal line-breaking.

---

## 5. Document Export Checklist

Before exporting a master `.md` document to PDF or DOCX:

- [ ] Frontmatter contains valid `title`, `date`, `status`, and `author`.
- [ ] Document title is an `H1` (`# Title`) and only appears once.
- [ ] Page breaks (`<div style="page-break-after: always;"></div>`) added before major sections.
- [ ] Tables fit within standard page widths (max 6 columns).
- [ ] All Mermaid diagrams compile without syntax errors.
- [ ] GFM callouts are formatted cleanly (`> [!NOTE]`).

---

## 6. Legacy Ingestion Pipelines (PDF/DOCX ➔ Markdown)

When modernizing existing legacy Word `.docx` or PDF documents into structured Markdown:

### Converting DOCX to Markdown (Preserving Tracked Changes)
```bash
pandoc --track-changes=all legacy-spec.docx -o modern-spec.md
```
*After conversion, inject standardized YAML frontmatter, replace ascii diagrams with Mermaid, and apply Notion-tier callouts.*

### Converting PDF to Markdown
Use Python `pypdf` or `pdfplumber` (see `pdf-official`) to extract raw text and tables, then restructure into one of our archetype templates.

---

## 7. Cross-Skill Delegation for Low-Level Binary Operations

`doc-writing` governs **authoring, structure, formatting, metadata, and compilation**. When tasks require deep binary-level file surgery, delegate directly to the dedicated utility skills:

| Specialized Task | Delegate To |
| :--- | :--- |
| **PDF Form Filling & Extraction**: Filling AcroForm fields, PDF OCR, page splicing, extracting coordinate-based tables. | **`pdf-official`** (`.skills/skills/pdf-official/`) |
| **Word OOXML Hacking**: Direct manipulation of `word/document.xml`, custom XML parts, low-level tracked change accept/reject scripting. | **`docx-official`** (`.skills/skills/docx-official/`) |

