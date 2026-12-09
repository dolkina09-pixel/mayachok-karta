import json
ren = {}
with open('roads.geojsonseq') as f:
    for line in f:
        line = line.strip().lstrip('\x1e')
        if not line: continue
        g = json.loads(line); t = g.get('properties', {})
        n = t.get('name')
        if not n: continue
        olds = set()
        for k in ('old_name', 'old_name:uk', 'old_name:ru', 'name:ru', 'official_name:ru', 'alt_name', 'old_name:en', 'name:en'):
            v = t.get(k)
            if v:
                for x in v.split(';'):
                    x = x.strip()
                    if x and x != n: olds.add((k, x))
        if not olds: continue
        c = g['geometry']['coordinates'][len(g['geometry']['coordinates']) // 2]
        for k, x in olds:
            key = (n, x)
            if key not in ren: ren[key] = [k, round(c[1], 4), round(c[0], 4)]
out = [[n, x, v[0], v[1], v[2]] for (n, x), v in ren.items()]
json.dump(out, open('qa/renames.json', 'w'), ensure_ascii=False)
st = []
with open('st.geojsonseq') as f:
    for line in f:
        line = line.strip().lstrip('\x1e')
        if not line: continue
        g = json.loads(line); t = g.get('properties', {})
        if t.get('station') != 'subway' and t.get('subway') != 'yes': continue
        geom = g['geometry']; c = geom['coordinates']
        while isinstance(c[0], list): c = c[0]
        st.append({'n': t.get('name'), 'ru': t.get('name:ru'), 'en': t.get('name:en'), 'old': t.get('old_name'), 'lat': round(c[1], 5), 'lon': round(c[0], 5), 'line': t.get('line') or t.get('colour')})
json.dump(st, open('qa/metro.json', 'w'), ensure_ascii=False)
print(len(out), 'renames;', len(st), 'metro')
