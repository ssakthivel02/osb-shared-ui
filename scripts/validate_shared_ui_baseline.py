import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
ui = json.loads((root / 'config/ui-policy.json').read_text())
components = json.loads((root / 'config/component-policy.json').read_text())

assert ui['wcagVersion'] == '2.2'
assert ui['wcagLevel'] == 'AA'
assert {'en-GB', 'ta-IN'} <= set(ui['requiredLocales'])
assert ui['keyboardOperable'] is True
assert ui['visibleFocus'] is True
assert ui['screenReaderSupport'] is True
assert ui['reducedMotionSupport'] is True
assert ui['clientAuthorisationClaimsTrusted'] is False
assert components['minimumTouchTargetPx'] >= 44
assert components['colourOnlyMeaningForbidden'] is True
assert components['asyncStatusAnnouncement'] is True
assert components['visualRegressionRequired'] is True
print('Shared UI baseline validation passed')
