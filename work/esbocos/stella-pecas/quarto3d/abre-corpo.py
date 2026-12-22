import struct,json,sys
b=open('s.vrm','rb').read()
n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); bin=b[28+n:]
json.dump(j,open('s.json','w'))
from PIL import Image; import io
for i,im in enumerate(j['images']):
    v=j['bufferViews'][im['bufferView']]; d=bin[v.get('byteOffset',0):][:v['byteLength']]
    I=Image.open(io.BytesIO(d)); print('img',i,im.get('name'),I.size,I.mode,len(d)); open(f'tex/{i}.png','wb').write(d)
for i,m in enumerate(j['materials']):
    p=m['pbrMetallicRoughness']; e=m['extensions'].get('VRMC_materials_mtoon',{})
    print('mat',i,m['name'],p.get('baseColorTexture'),m.get('alphaMode'),{k:v for k,v in e.items() if k in('shadeMultiplyTexture','shadeColorFactor','outlineWidthMode','outlineWidthFactor','matcapTexture','rimMultiplyTexture')}, [round(x,2) for x in p.get('baseColorFactor',[1])])
for m in j['meshes']: print(m['name'],[ (p['material'],j['accessors'][p['indices']]['count']) for p in m['primitives']],len(m['primitives'][0].get('targets',[])))
print(list(j['extensions']['VRMC_vrm']['expressions']['preset']), list(j['extensions']))
