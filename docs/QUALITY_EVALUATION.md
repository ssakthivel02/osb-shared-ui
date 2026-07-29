# Shared UI Quality Evaluation

Required evidence:
- Keyboard-only operation and visible focus for every interactive component.
- Screen-reader names, roles, states and live announcements are verified.
- Text reflows at 400% zoom without loss of operation or meaning.
- Touch targets meet the minimum size and do not overlap.
- English and Tamil content preserve meaning, layout and error recovery.
- Loading, empty, error, offline, disabled and success states are represented.
- Visual regression covers supported themes, breakpoints and states.
- Components do not authorise access from client-provided identity claims.
- Dependency, bundle-size and browser-compatibility checks pass.

A green policy validator is necessary but is not production evidence.
