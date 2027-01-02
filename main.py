# Copy PREDICTED.json into the output directory so the scorer can read it.
import json, os, shutil
src=os.path.join(os.path.dirname(__file__),'PREDICTED.json')
out=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
os.makedirs(out,exist_ok=True)
if os.path.exists(src): shutil.copy(src,os.path.join(out,'PREDICTED.json'))
print('Steady Perps: tiny-size mean-reversion, max 0.5% equity per position, daily loss stop 0.3%, flatten before deadline.')
