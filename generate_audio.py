import asyncio,json,re,pathlib,edge_tts
html=pathlib.Path("index.html").read_text()
data=json.JSONDecoder().raw_decode(html.split("const D=",1)[1])[0]
texts={"你好，欢迎学习语文。","妈，麻，马，骂"}
for term in data:
 for lesson in term:
  texts.add(lesson[3])
  texts.update(w.split(" ",1)[0] for w in lesson[2].split(";"))
out=pathlib.Path("audio")
out.mkdir(exist_ok=True)
async def main():
 for t in sorted(texts):
  p=out/("-".join(format(ord(c),"x") for c in t)+".mp3")
  if p.exists() and p.stat().st_size>0: continue
  for attempt in range(3):
   try:
    await edge_tts.Communicate(t,"zh-CN-YunxiNeural",rate="-20%",pitch="-15Hz").save(str(p)+".tmp")
    pathlib.Path(str(p)+".tmp").replace(p)
    break
   except Exception:
    if attempt==2: raise
    await asyncio.sleep(5*(attempt+1))
  await asyncio.sleep(.5)
asyncio.run(main())
