# iGaming ISO 8583 & MCC 7995 Decline Codes Dataset (2026)

Open machine-readable benchmark of **113 ISO 8583 card decline response codes**, **Visa Category 1-4 retry thresholds**, and **16 Mastercard Merchant Advice Codes (MAC)** audited specifically for **MCC 7995** (Online Gambling / Betting) acquiring and payment orchestration.

- Live Interactive Lookup & Retry Matrix: [MCC 7995 Retry Limits & Cascading Rules](https://igamingdeclinecodes.com/cascading/mcc-7995-retry-limits/)
- High-Frequency Code Breakdowns: [Declined:9G (Visa Cardholder Block)](https://igamingdeclinecodes.com/codes/iso-9g-blocked-by-cardholder-contact-cardholder-vis/) | [CRD 78 Blocked First Used](https://igamingdeclinecodes.com/codes/iso-78-blocked-first-used-or-special-condition-card/) | [ISO 65 SCA Required](https://igamingdeclinecodes.com/codes/iso-65-authentication-required-sca-3ds2/)
- Mastercard MAC & Payment Orchestration: [Mastercard Merchant Advice Code Matrix](https://igamingorchestration.com/glossary/mastercard-mac/) | [Smart Cascading & Cashier Architecture](https://scaleavant.com/payments/orchestration-and-cascading/)

## Files Included

| File | Description | Records |
|---|---|---:|
| `decline_codes_mcc7995.csv` | Full ISO 8583 response matrix with Visa categories, retry flags, and MCC 7995 cascading notes | 113 |
| `decline_codes_mcc7995.json` | Structured JSON bundle for payment router rules engines | 113 |
| `mastercard_mac_rules.csv` | Mastercard Merchant Advice Codes (01, 02, 03, 21, 24, 29) and fee-avoidance guidance | 16 |
| `retry_validator.py` | Zero-dependency Python CLI to validate retry & cascade eligibility per response code | CLI |

## High-Impact MCC 7995 Decline Codes Snapshot

| Code | Meaning | Class | Visa Category | Cascade Allowed |
|---|---|---|---|---|
| `05` | Do not honour (generic decline) | soft | 4 | conditional |
| `14` | Invalid card number (no such number) | hard | 1 | no |
| `46` | Closed account | hard | 1 | no |
| `51` | Not sufficient funds | soft | 2 | conditional |
| `57` | Transaction not permitted to cardholder | hard | 1 | no |
| `58` | Transaction not permitted to terminal/acquirer | hard | 4 | no |
| `61` | Exceeds approval/withdrawal amount limit | soft | 2 | conditional |
| `63` | Security violation | fraud/security | 4 | no |
| `65` | Exceeds withdrawal frequency limit (Mastercard in EEA/UK: additional authentication / SCA required) | soft | 2 | conditional |
| `78` | Blocked, first used or special condition (card not activated / temporarily blocked) [Visa] | soft | 2 | conditional |
| `86` | Cannot verify PIN | soft | 2 | conditional |
| `93` | Transaction cannot be completed, violation of law | hard | 2 | no |
| `9G` | Blocked by cardholder / contact cardholder (Visa) | soft | 2 | conditional |
| `N7` | Decline for CVV2 failure (Visa) | soft | 3 | conditional |

## Quick CLI Usage

```bash
python retry_validator.py 9G 78 58 65 63 51
```

## Citation & Provenance

Maintained by **ScaleAvant Research** (ORCID `0009-0002-1750-3723`). See `CITATION.cff` for academic/industry citation metadata. License: CC-BY-4.0 (data), MIT (scripts).
