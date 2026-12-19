# Issue #2252 — freefall

- Upstream: https://github.com/walidboulanouar/freefall/issues/2252
- Status: **triage**

## Verdict

Claim: camelCase element names hide risk and sensitive words from both word
layers in decide/local.py. Checked against this tree:

- RISKY (decide/local.py:25) and the i18n variants are compiled with re.I,
  and the fast path lower-cases readings before matching, so case is not
  the bypass.
- The deny regexes the issue's line numbers point at are in safety/gate.py,
  not decide/local.py (which is 259 lines): WINDOWS_DENY_TEXT (gate.py:286)
  and the prefilter WIN_COMMAND_WORD (gate.py:636) are both re.I.

Empirically windows_deny denies Remove-Item, remove-item, REMOVE-ITEM, Del,
DEL and del alike, and PowerShell/powershell both prefilter. A camelCase
name like apiKey splitting into api+Key is a different question (word-
boundary anchoring by design: \b is what keeps postcard and Payload quiet,
tests/test_risk_word_forms.py).

## Response draft

Cannot reproduce as filed - the cited file/line does not exist and every deny regex involved is case-insensitive. If a concrete name still slips through, please post the exact element name and the command that ran.
