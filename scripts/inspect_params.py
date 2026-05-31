import json

wf=json.load(open(r'C:\OfficeProgram\ComfyUI\workflows\wan22-animate-tutorial.json','r'))

# Find the INTConstant nodes
int_nodes = [n for n in wf['nodes'] if n['type'] == 'INTConstant']
print('=== INTConstant nodes ===')
for n in int_nodes:
    print(f'id={n["id"]}, title={n.get("title","")}, widgets_values={n.get("widgets_values")}')

# Find links TO or FROM these INTConstant nodes
int_ids = {n['id'] for n in int_nodes}
print('\n=== Links involving INTConstant ===')
for l in wf['links']:
    if l[1] in int_ids or l[3] in int_ids:
        src = [n for n in wf['nodes'] if n['id']==l[1]][0]
        tgt = [n for n in wf['nodes'] if n['id']==l[3]][0]
        print(f'  link {l[0]}: {src["type"]}({l[1]}).output[{l[2]}] -> {tgt["type"]}({l[3]}).input[{l[4]}]')

# AnimateEmbeds connections
ae = [n for n in wf['nodes'] if n['type']=='WanVideoAnimateEmbeds'][0]
print(f'\n=== AnimateEmbeds id={ae["id"]} ===')
print(f'widgets_values: {ae.get("widgets_values")}')
print('inputs:')
for i,inp in enumerate(ae.get('inputs',[])):
    lk = inp.get('link')
    if lk:
        src_link = [l for l in wf['links'] if l[0]==lk][0]
        src_node = [n for n in wf['nodes'] if n['id']==src_link[1]][0]
        print(f'  [{i}] {inp["name"]} <- {src_node["type"]}({src_link[1]}).output[{src_link[2]}]')
    else:
        print(f'  [{i}] {inp["name"]}: no link (uses widget default)')

# BlockSwap
bs = [n for n in wf['nodes'] if n['type']=='WanVideoBlockSwap'][0]
print(f'\n=== WanVideoBlockSwap id={bs["id"]} ===')
print(f'widgets_values: {bs.get("widgets_values")}')
