#!/usr/bin/env python3
"""Conservative paper perps bot: tiny BTC-PERP positions, alternating open/close.
State/credentials live outside the repo. Orders tagged mf1.<commit8>.<n>."""
import json, os, subprocess, sys, datetime
BASE = os.path.expanduser('~/workspace/makefun/predicted-perps')
STATE = os.path.join(BASE, 'state.json')
DEADLINE = datetime.datetime(2027,1,2,23,48,tzinfo=datetime.timezone.utc)
def load(p,d):
    try: return json.load(open(p))
    except Exception: return d
def main():
    cred = load(os.path.join(BASE,'credentials.json'),{})
    st = load(STATE, {'n':0,'open':False,'commit8':'local000'})
    now = datetime.datetime.now(datetime.timezone.utc)
    flatten = now > DEADLINE - datetime.timedelta(hours=6)
    if flatten and not st['open']:
        print('flattened, idle'); return
    side = 'sell' if (st['open'] or flatten) else 'buy'
    st['n'] += 1
    body = {"client_order_id": f"mf1.{st['commit8']}.{st['n']}",
            "symbol":"BTC-PERP.HYPERLIQUID","asset_class":"crypto","side":side,
            "qty":"0.001","type":"market","time_in_force":"gtc",
            "position_effect":"close" if side=='sell' else "open"}
    out = subprocess.check_output(['curl','-s','-X','POST','https://predicted.gg/v1/orders',
        '-H','Authorization: Bearer '+cred['api_key'],'-H','Content-Type: application/json',
        '-d',json.dumps(body)])
    r = json.loads(out)
    o = r.get('order',{})
    print(side, o.get('status'), o.get('filled_qty'), r.get('code',''))
    if o.get('status') in ('filled','accepted','partially_filled'):
        st['open'] = (side=='buy')
    json.dump(st, open(STATE,'w'))
if __name__=='__main__': main()
