import json, sys

wf_path = r'C:\OfficeProgram\ComfyUI\workflows\wan22-animate-tutorial.json'

with open(wf_path, 'r') as f:
    wf = json.load(f)

print(f'Loaded: {len(wf["nodes"])} nodes, {len(wf["links"])} links')

new_id = max(l[0] for l in wf['links']) + 1
print(f'New link id: {new_id}')

# Append new link
wf['links'].append([new_id, 110, 0, 27, 5, 'WANVIDCONTEXT'])

# Update source node (110) output
for n in wf['nodes']:
    if n['id'] == 110:
        n['outputs'][0]['links'].append(new_id)
        print('Updated node 110 outputs')
    if n['id'] == 27:
        n['inputs'][5]['link'] = new_id
        print('Updated node 27 input[5]')

# Save
with open(wf_path, 'w') as f:
    json.dump(wf, f, indent=2)

print('SAVED successfully')

# Verify
with open(wf_path, 'r') as f:
    wf2 = json.load(f)
n27 = [n for n in wf2['nodes'] if n['id'] == 27][0]
print(f'Verify - Sampler input[5] link: {n27["inputs"][5]["link"]}')
n110 = [n for n in wf2['nodes'] if n['id'] == 110][0]
print(f'Verify - ContextOptions output links: {n110["outputs"][0]["links"]}')
