def accepted(props):
    forbidden = {
        'trust_client_role', 'trust_client_tenant', 'unsafe_html',
        'hide_focus', 'colour_only_error', 'sensitive_local_storage',
        'destructive_action_without_confirmation'
    }
    return not any(props.get(key) for key in forbidden)

cases = [
    {'trust_client_role': True},
    {'trust_client_tenant': True},
    {'unsafe_html': True},
    {'hide_focus': True},
    {'colour_only_error': True},
    {'sensitive_local_storage': True},
    {'destructive_action_without_confirmation': True},
]
assert all(accepted(case) is False for case in cases)
assert accepted({'trust_client_role': False, 'hide_focus': False}) is True
print('Shared UI safety cases passed')
