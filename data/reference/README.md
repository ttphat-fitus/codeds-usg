# Reference data

`public_suffix_list_2026-12-05.dat` is the Public Suffix List snapshot downloaded from the official source on 2026-12-05:

- Source: <https://publicsuffix.org/list/public_suffix_list.dat>
- PSL version: `2026-12-04_13-30-33_UTC`
- PSL commit: `e8eb4e2ec0f51ab750eebb0accb2d04b3695cd50`
- SHA-256: `ffa5ce24acb15d540cfca9b976fa5ab8ada9fe387247df0a903d5b9d63e053d8`
- License: Mozilla Public License 2.0, as stated in the snapshot header

`src/domain_utils.py` configures `tldextract` to use this local file with private suffix rules disabled. This keeps domain parsing stable across runs and avoids a network fetch. IP hosts and hosts that cannot be resolved to an ICANN registrable domain receive explicit fallback statuses in the analysis.
