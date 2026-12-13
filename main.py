import os
p = next(os.scandir('/input')).path
d = open(p).read().split()[1:]
out = open('/output' + p[6:-2] + 'out', 'w')
while d:
  r = int(d[0])
  w = int(d[1]) + 1
  h = '#' * w
  g = h + '#'.join(d[2:r + 2]) + h
  d = d[r + 2:]
  s = {g.find('E'): 0}
  q = list(s)
  for x in q:
    for y in (x - 1, x + 1, x - w, x + w):
      if y not in s and g[y] != '#':
        s[y] = s[x] + 1
        q.append(y)
  print(s.get(g.find('S'), -1), file=out)
