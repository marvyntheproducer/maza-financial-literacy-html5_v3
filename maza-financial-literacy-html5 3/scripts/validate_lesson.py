#!/usr/bin/env python3
"""
validate_lesson.py — mechanical QA gate for MAZA financial literacy HTML5 lessons.

Checks what CAN be checked in code, based on:
  - references/quality-standards.md (the CRIV checklist)
  - references/known-pitfalls.md (real defects already caught in past content)

This does NOT replace human/device QA. It cannot check: whether touch actually works on
a real phone, audio tone/clarity, narrator voice consistency, pedagogical fit, or whether
the mic component behaves correctly inside the Learning Passport webview specifically.
Those still need a person and a real device.

Usage:
    python3 validate_lesson.py path/to/lesson.html
Exit code 0 = no blocking failures (warnings may still exist).
Exit code 1 = at least one blocking failure found.
"""

import sys
import os
import re

MAX_FILE_SIZE_MB_WARN = 5
MAX_FILE_SIZE_MB_FAIL = 50

# Post-1990 / Brazilian-orthography forms that should not appear in visible/narration text.
# Chosen so they do NOT falsely match the correct pre-1990 spellings (verified: e.g. "ativo"
# is not a contiguous substring of "activo", "objetivo" is not a substring of "objectivo").
POST_1990_FLAGS = [
    "objetivo", "ativo", "ativa", "ativamente", "ação", "ações",
    "correto", "correta", "corretamente", "caraterística", "ótimo",
    "direto", "direta", "diretamente", "fato ",
]

EXTERNAL_URL_PATTERN = re.compile(r'''(src|href)\s*=\s*["']https?://''', re.IGNORECASE)
IFRAME_PATTERN = re.compile(r'<iframe', re.IGNORECASE)
EMPTY_ALT_PATTERN = re.compile(r'<img\b(?![^>]*\balt=)[^>]*>', re.IGNORECASE)
BLANK_ALT_PATTERN = re.compile(r'<img\b[^>]*\balt=["\']\s*["\'][^>]*>', re.IGNORECASE)
LOCALSTORAGE_PATTERN = re.compile(r'\b(localStorage|sessionStorage)\b')
FETCH_PATTERN = re.compile(r'\bfetch\s*\(|XMLHttpRequest')
TIMER_KEYWORDS = re.compile(r'\b(countdown|timeLeft|timeRemaining|timerSeconds)\b', re.IGNORECASE)
SPEECH_RECOGNITION_PATTERN = re.compile(r'SpeechRecognition|webkitSpeechRecognition')


def check(path):
    failures = []
    warnings = []

    if not os.path.isfile(path):
        print(f"ERROR: file not found: {path}")
        sys.exit(1)

    size_mb = os.path.getsize(path) / (1024 * 1024)
    if size_mb > MAX_FILE_SIZE_MB_FAIL:
        failures.append(f"File is {size_mb:.1f}MB — over the {MAX_FILE_SIZE_MB_FAIL}MB hard limit.")
    elif size_mb > MAX_FILE_SIZE_MB_WARN:
        warnings.append(f"File is {size_mb:.1f}MB — large for a low-bandwidth offline lesson. Compress embedded audio/images if possible.")

    with open(path, "r", encoding="utf-8", errors="replace") as f:
        content = f.read()

    # --- Offline / no external dependency checks ---
    ext_matches = EXTERNAL_URL_PATTERN.findall(content)
    if ext_matches:
        failures.append(f"Found {len(ext_matches)} external http(s):// reference(s) — must be offline-only.")

    if IFRAME_PATTERN.search(content):
        failures.append("Found <iframe> — not allowed per LP/MAZA HTML5 standards.")

    if FETCH_PATTERN.search(content):
        warnings.append("Found fetch()/XMLHttpRequest — confirm this isn't calling anything external (breaks offline use).")

    if SPEECH_RECOGNITION_PATTERN.search(content):
        failures.append(
            "Found SpeechRecognition API usage — mic exercises must be record-and-playback "
            "only, never speech recognition/grading (requires network, unreliable for "
            "Mozambican Portuguese, see SKILL.md)."
        )

    # --- Accessibility ---
    if EMPTY_ALT_PATTERN.search(content):
        failures.append("Found <img> tag with no alt attribute at all.")
    blank_alts = BLANK_ALT_PATTERN.findall(content)
    if blank_alts:
        warnings.append(f"Found {len(blank_alts)} <img> tag(s) with an empty alt=\"\" — confirm this is intentional (decorative only), not a missed description.")

    # --- Portuguese orthography ---
    lowered = content.lower()
    found_flags = sorted({w.strip() for w in POST_1990_FLAGS if w in lowered})
    if found_flags:
        warnings.append(
            "Possible post-1990/Brazilian Portuguese spelling(s) found in the file: "
            + ", ".join(found_flags)
            + " — check against references/portuguese-style.md. (This is a substring "
              "scan and may catch false positives inside longer words; verify manually.)"
        )

    # --- Timer / scoring pressure ---
    if TIMER_KEYWORDS.search(content):
        warnings.append(
            "Found timer-related variable name(s) — confirm no time-based scoring penalty "
            "exists, and that no timer can expire while narration is still playing "
            "(see known-pitfalls.md)."
        )

    # --- Shared-device score persistence ---
    if LOCALSTORAGE_PATTERN.search(content):
        warnings.append(
            "Found localStorage/sessionStorage usage — confirm this isn't persisting scores "
            "across different users on a shared device (a real past defect), and note "
            "browser storage APIs are also disallowed inside claude.ai artifacts specifically."
        )

    # --- Minimal-JS sanity check (heuristic, not exhaustive) ---
    script_blocks = re.findall(r'<script[^>]*>(.*?)</script>', content, re.DOTALL | re.IGNORECASE)
    total_js_chars = sum(len(s) for s in script_blocks)
    if total_js_chars > 20000:
        warnings.append(
            f"Inline JS is quite large ({total_js_chars} chars) — confirm this is still "
            "\"minimal JS\" per the LP/MAZA standard and not pulling in unnecessary complexity."
        )

    return failures, warnings


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 validate_lesson.py path/to/lesson.html")
        sys.exit(1)

    path = sys.argv[1]
    failures, warnings = check(path)

    print(f"\nValidation report: {path}\n" + "=" * 50)

    if failures:
        print(f"\n❌ {len(failures)} BLOCKING FAILURE(S):")
        for f in failures:
            print(f"  - {f}")
    else:
        print("\n✅ No blocking failures.")

    if warnings:
        print(f"\n⚠️  {len(warnings)} WARNING(S) — review before delivery:")
        for w in warnings:
            print(f"  - {w}")

    print(
        "\nReminder: this script cannot check touch behaviour on a real device, audio "
        "quality/tone, narrator voice consistency, or pedagogical fit. Those still need "
        "human review — see SKILL.md step 7."
    )

    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
