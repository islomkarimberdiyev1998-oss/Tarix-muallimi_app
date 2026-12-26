import sys, certifi
certifi.where = lambda: '/root/.ccr/ca-bundle.crt'
import edge_tts.communicate as c
try: c.certifi.where = certifi.where
except Exception: pass
import ssl
try: c._SSL_CTX = ssl.create_default_context(cafile='/root/.ccr/ca-bundle.crt')
except Exception: pass
import asyncio, edge_tts
async def m(text, out, voice, rate, subs):
    com = edge_tts.Communicate(text, voice, rate=rate, boundary='WordBoundary', pitch=sys.argv[6] if len(sys.argv) > 6 else '+0Hz')
    sm = edge_tts.SubMaker()
    with open(out,'wb') as f:
        async for ch in com.stream():
            if ch['type']=='audio': f.write(ch['data'])
            elif ch['type'] in ('WordBoundary','SentenceBoundary'): sm.feed(ch)
    open(subs,'w').write(sm.get_srt())
asyncio.run(m(open(sys.argv[1]).read(), sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]))
