# Shared UI Threat Model

## Protected assets
User identity context, tenant context, entitlement state, form data, navigation state, localisation content and accessibility semantics.

## Principal threats
- Client-side privilege or tenant manipulation
- Unsafe HTML, script injection and open redirects
- Sensitive data exposed through browser storage or telemetry
- Clickjacking, deceptive overlays and inaccessible security prompts
- Component drift that removes labels, focus or error handling
- Supply-chain compromise in shared dependencies
- Localisation gaps that hide consent or security meaning

## Required controls
Server-authoritative access decisions, safe encoding, CSP-compatible components, no sensitive persistence, dependency review, semantic HTML, accessible confirmations, bilingual parity, versioned releases and audited breaking changes.
