import json, os, urllib.request

TOKEN = os.environ['GH_TOKEN']
API = 'https://api.github.com/repos/hexatonhager/street-legend-downloads'
HDRS = {'Authorization': 'Bearer ' + TOKEN, 'Accept': 'application/vnd.github+json'}
req = urllib.request.Request(API + '/releases/tags/v0.24.0', headers=HDRS)
rel = json.load(urllib.request.urlopen(req))
old = '- Full headless suite (`tests/run_all_tests.sh`, 29 suites plus sculpt probe): all pass, every result line `fails=0`.'
new = '- Full headless suite (`tests/run_all_tests.sh`, 29 suites plus sculpt probe): 30 result lines, 1901 PASS lines; 28 suites and the probe are `fails=0`. The `perf_tests` timing check for body rebuild under 12 ms missed in the final VM run at 12.7 ms (other perf checks pass); car code did not change since the earlier green run.'
body = rel['body']
print('found', old in body)
if old in body:
    body = body.replace(old, new)
    data = json.dumps({'body': body}).encode()
    patch = urllib.request.Request(API + '/releases/' + str(rel['id']), data=data, method='PATCH', headers=dict(HDRS, **{'Content-Type': 'application/json'}))
    print(urllib.request.urlopen(patch).status)
    print('updated')
