import json

wf_path = r'C:\OfficeProgram\ComfyUI\user\default\workflows\wan22-animate-tutorial.json'
with open(wf_path, 'r', encoding='utf-8') as f:
    wf = json.load(f)

changes = []

# 1-4: 修改参数
for n in wf['nodes']:
    if n['id'] == 150:
        old = n['widgets_values'][0]
        n['widgets_values'][0] = 832
        changes.append(f'INT width: {old} -> 832')
    if n['id'] == 151:
        old = n['widgets_values'][0]
        n['widgets_values'][0] = 480
        changes.append(f'INT height: {old} -> 480')
    if n['id'] == 62:
        old = n['widgets_values'][4]
        n['widgets_values'][4] = 81
        changes.append(f'AnimEmbeds fws: {old} -> 81')
    if n['id'] == 51:
        old = n['widgets_values'][0]
        n['widgets_values'][0] = 38
        changes.append(f'BlockSwap bts: {old} -> 38')

# 5: context_options 连线 (110.output[0] -> 27.input[5])
existing_links = {(l[0], l[1], l[2], l[3], l[4]) for l in wf['links']}
target_link = (327, 110, 0, 27, 5)  # by signature
exists = any(l[1]==110 and l[2]==0 and l[3]==27 and l[4]==5 for l in wf['links'])
if not exists:
    new_id = max(l[0] for l in wf['links']) + 1
    wf['links'].append([new_id, 110, 0, 27, 5, 'WANVIDCONTEXT'])
    for n in wf['nodes']:
        if n['id'] == 110:
            n['outputs'][0]['links'].append(new_id)
        if n['id'] == 27:
            n['inputs'][5]['link'] = new_id
    changes.append(f'context_options link: None -> {new_id}')
else:
    changes.append('context_options link: already connected')

with open(wf_path, 'w', encoding='utf-8') as f:
    json.dump(wf, f, indent=2)

for c in changes:
    print(f'  [OK] {c}')

# Verify
with open(wf_path, 'r', encoding='utf-8') as f:
    wf2 = json.load(f)
for n in wf2['nodes']:
    if n['id'] == 150: print(f'Verify w={n["widgets_values"]}')
    if n['id'] == 151: print(f'Verify h={n["widgets_values"]}')
    if n['id'] == 62: print(f'Verify fws={n["widgets_values"][4]}')
    if n['id'] == 51: print(f'Verify bts={n["widgets_values"][0]}')
    if n['id'] == 27: print(f'Verify ctx_link={n["inputs"][5]["link"]}')
