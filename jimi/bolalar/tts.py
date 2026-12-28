import asyncio,ssl,edge_tts,sys,os,subprocess
L={'intro':"Salom, bolajonlar! Kim yashiringan? Keling, topamiz!",
'q1':"Quloqlari uzun-uzun, sabzini yaxshi ko'radi. Kim bu?",'a1':"Bu, quyon!",
'q2':"Yoli qalin, ovozi baland, hayvonlar shohi. Kim bu?",'a2':"Bu, sher!",
'q3':"Xartumi uzun, o'zi juda katta. Kim bu?",'a3':"Bu, fil!",
'q4':"Muz ustida yuradi, baliqni yaxshi ko'radi. Kim bu?",'a4':"Bu, pingvin!",
'outro':"Barakalla! Hammasini topdingiz! Yana o'ynaymizmi?"}
import edge_tts.communicate as c
try: c._SSL_CTX=ssl.create_default_context(cafile='/root/.ccr/ca-bundle.crt')
except Exception as e: print(e)
async def m():
  for k,t in L.items():
    p=f'{sys.argv[1]}/{k}.mp3'
    await edge_tts.Communicate(t,'uz-UZ-MadinaNeural',rate='+8%',pitch='+25Hz',proxy=os.environ.get('HTTPS_PROXY')).save(p)
    print(k,subprocess.check_output(['ffprobe','-v','0','-show_entries','format=duration','-of','csv=p=0',p]).decode().strip())
asyncio.run(m())
