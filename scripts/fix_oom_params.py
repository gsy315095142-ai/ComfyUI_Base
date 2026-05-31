import json

wf_path = r'C:\OfficeProgram\ComfyUI\workflows\wan22-animate-tutorial.json'
with open(wf_path, 'r') as f:
    wf = json.load(f)

changes = []

# 1. INTConstant width: 1280 -> 832
for n in wf['nodes']:
    if n['id'] == 150:
        old_v = n['widgets_values'][0]
        n['widgets_values'][0] = 832
        changes.append(f'INTConstant width: {old_v} -> 832')
    # 2. INTConstant height: 720 -> 480
    if n['id'] == 151:
        old_v = n['widgets_values'][0]
        n['widgets_values'][0] = 480
        changes.append(f'INTConstant height: {old_v} -> 480')
    # 3. AnimateEmbeds frame_window_size: 77 -> 81
    if n['id'] == 62:
        # widgets_values: [832, 480, 501, False, 77, 'disabled', 1, 1, False]
        #                    ^0    ^1    ^2   ^3     ^4     ^5        ^6 ^7  ^8
        old_v = n['widgets_values'][4]
        n['widgets_values'][4] = 81
        changes.append(f'AnimateEmbeds frame_window_size: {old_v} -> 81')
    # 4. BlockSwap blocks_to_swap: 25 -> 38
    if n['id'] == 51:
        # widgets_values: [25, False, False, True, 0, 1, False]
        old_v = n['widgets_values'][0]
        n['widgets_values'][0] = 38
        changes.append(f'BlockSwap blocks_to_swap: {old_v} -> 38')

with open(wf_path, 'w') as f:
    json.dump(wf, f, indent=2)

print('Changes made:')
for c in changes:
    print(f'  ✓ {c}')

# Verify
with open(wf_path, 'r') as f:
    wf2 = json.load(f)
for n in wf2['nodes']:
    if n['id'] == 150:
        print(f'Verify INTConstant(150): {n["widgets_values"]}')
    if n['id'] == 151:
        print(f'Verify INTConstant(151): {n["widgets_values"]}')
    if n['id'] == 62:
        print(f'Verify AnimateEmbeds(62) fws: {n["widgets_values"][4]}')
    if n['id'] == 51:
        print(f'Verify BlockSwap(51) bts: {n["widgets_values"][0]}')
