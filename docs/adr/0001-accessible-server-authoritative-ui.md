# ADR 0001: Accessible, server-authoritative shared UI

## Decision
Shared components present identity, tenant and entitlement state but never make authoritative access decisions from client-controlled claims. Components must expose semantic structure, complete keyboard operation, accessible status messaging and English/Tamil parity.

## Consequences
Security-sensitive components require explicit threat review. Breaking semantic or interaction changes require versioning, migration guidance and consumer evidence. Visual appearance alone is not acceptance evidence.
