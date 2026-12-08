"""Adaptive pacing for locally aligned Digital Lab WAV scenes. Never overwrite the source."""
import hashlib,json,math,re,subprocess,sys,wave
from pathlib import Path
from speech_pause import quiet_cut

def boundaries(scene):
    tokens=[t for t in scene['narration'].split() if re.search(r'\w',t)]
    marks={}
    count=0
    for beat in scene.get('beats',[])[:-1]:
        count+=sum(bool(re.search(r'\w',t)) for t in beat['text'].split())
        if scene.get('kind') not in ('phonetics','pronunciation') or beat.get('pauseAfter') is not None:marks[count]=beat.get('pauseAfter')
    previous=0
    for i,t in enumerate(tokens,1):
        t=t.rstrip('»”")]}')
        question=t.endswith(('?','؟'))
        stop=question or (t.endswith(('.','!','。','…')) and not re.fullmatch(r'(?:M|Mme|Mlle|Dr|Pr|p|ex|etc|[A-Z]|(?:[A-Z]\.)+[A-Z])\.',t))
        if scene.get('kind') in ('phonetics','pronunciation') and i<len(tokens):stop=False
        if not stop and i not in marks and i!=len(tokens):continue
        target=.45 if not stop else .55 if i-previous<=6 else .7 if i-previous<=15 else .85
        if question:target=1.05
        elif stop and re.search('verification|example|exemple|property|summary|synth|proof|demonstr',scene.get('kind','')):target=max(.85,target)
        if marks.get(i) is not None:target=marks[i]
        if not 0<target<=3:raise ValueError('Invalid pauseAfter')
        yield i,target
        previous=i

def prepare(scene,root,override=None):
    source=Path('public')/scene['audio']
    if not source.resolve().is_relative_to(Path('public').resolve()):raise ValueError('Audio outside public')
    side=source.parent/'alignment'/(source.stem+'.json')
    if not side.exists():side=source.parent/'alignment'/(scene['id']+'.json')
    target=root/(scene['id']+'.wav')
    if target.resolve()==source.resolve() or target.parent.resolve()!=root.resolve():raise ValueError('Unsafe output path')
    align=json.loads(side.read_text(encoding='utf8'))
    sig=lambda p:hashlib.sha256(p.read_bytes()+scene['narration'].encode()).hexdigest()
    if align['signature']!=sig(source):raise ValueError('Stale alignment '+scene['id'])
    words=align['words']
    if not words:raise ValueError('Empty alignment')
    with wave.open(str(source)) as w:
        params=w.getparams();pcm=w.readframes(w.getnframes())
    rate=params.framerate;channels=params.nchannels;width=2*channels
    if params.sampwidth!=2:raise ValueError('PCM16 required')
    original=len(pcm)/width/rate
    cuts=[];skipped=[]
    targets=list(boundaries(scene))
    if not targets or targets[-1][0]!=len(words):raise ValueError('Re-align narration '+scene['id'])
    speed=.94 if len(words)/original>=2.35 else .97 if len(words)/original>=1.8 else 1
    if scene.get('kind') in ('pronunciation','phonetics'):speed=1
    fmt=['-f','s16le','-ar',str(rate),'-ac',str(channels)]
    if speed!=1:
        pcm=subprocess.check_output(['ffmpeg','-v','error',*fmt,'-i','pipe:0','-af',f'atempo={speed}',*fmt,'pipe:1'],input=pcm)
    duration=len(pcm)/width/rate
    factor=duration/original
    for i,desired in targets:
        left=words[i-1]['end']*factor
        right=words[i]['start']*factor if i<len(words) else duration
        gap=max(0,right-left)
        extra=max(0,(override if override is not None else desired)-gap)
        if extra<.04:continue
        sample=len(pcm)//width if i==len(words) else quiet_cut(pcm,rate,2,channels,left,right)
        if sample is None or right<left or (cuts and sample<=cuts[-1]['sample']):
            skipped.append(dict(word=i,reason='No safe PCM gap'));continue
        cuts.append(dict(sample=sample,frames=round(extra*rate),originalGap=round(gap,3),word=i))
    chunks=[];last=0
    for c in cuts:
        pos=c['sample']*width
        chunks.extend([pcm[last:pos],bytes(c['frames']*width)]);last=pos
    chunks.append(pcm[last:])
    with wave.open(str(target),'wb') as w:w.setparams(params);w.writeframes(b''.join(chunks))
    def shift(t):
        return t*factor+sum(c['frames']/rate for c in cuts if c['word']<len(words) and c['sample']/rate<t*factor)
    for j,word in enumerate(words):
        offset=sum(c['frames']/rate for c in cuts if c['word']<=j)
        for k in ('start','end'):word[k]=round(word[k]*factor+offset,3)
    align.update(signature=sig(target),pauseEdits=cuts,skippedUnsafePauseEdits=skipped,adaptiveSpeed=speed)
    (root/'alignment'/(target.stem+'.json')).write_text(json.dumps(align,ensure_ascii=False),encoding='utf8')
    receipt=Path(str(source)+'.json')
    meta=json.loads(receipt.read_text(encoding='utf8')) if receipt.exists() else {}
    meta.update(sourceAudio=scene['audio'],processing='adaptive-v1',speed=speed)
    Path(str(target)+'.json').write_text(json.dumps(meta),encoding='utf8')
    scene['audio']=target.relative_to('public').as_posix()
    if 'durationInFrames' in scene:
        def frame(f):return round(shift(f/30)*30)
        def retime(obj):
            if isinstance(obj,list):
                for o in obj:retime(o)
            if isinstance(obj,dict):
                for k,v in obj.items():
                    if k in ('frame','from','pulseFrame','toFrame','endFrame','startFrame','start','end') and isinstance(v,int):obj[k]=frame(v)
                    elif k=='cues' and isinstance(v,dict):obj[k]={key:frame(n) for key,n in v.items()}
                    else:retime(v)
        retime(scene)
        # Only resolve unambiguous literal cues. Keep explicit timings and linked diagrams intact.
        norm=lambda v:re.sub(r'[^\w]','',v.casefold())
        spoken=[norm(w['word']) for w in words]
        for item in scene.get('art',[]):
            if item.get('kind')!='text' or any(k in item for k in ('frame','pulseFrame','pulse','moveFrom','to','toFrame')):continue
            at=item['at']
            start=scene['beats'][at]['from']
            stop=scene['beats'][at+1]['from'] if at+1<len(scene['beats']) else math.inf
            phrase=[norm(w) for w in item['value'].split() if norm(w)]
            if not phrase:continue
            hits=[round(w['start']*30) for j,w in enumerate(words) if start<=round(w['start']*30)<stop-20 and spoken[j:j+len(phrase)]==phrase]
            if len(hits)==1:
                if at>0:item['frame']=hits[0]
                if not item.get('color'):item['pulseFrame']=hits[0]
        for event in scene.get('events',[]):
            if 'to' in event:event['to']=frame(event['to'])
        scene['durationInFrames']=math.ceil((duration+sum(c['frames']/rate for c in cuts)+max(0,scene['durationInFrames']/30-original-sum(c['frames']/rate for c in cuts if c['word']==len(words))))*30)
    return dict(id=scene['id'],speed=speed,pausesAdded=len(cuts),secondsAdded=round(sum(c['frames']/rate for c in cuts),3),unsafePausesSkipped=len(skipped))

def process(plan,root,override=None,render=False):
    (root/'alignment').mkdir(parents=True,exist_ok=True)
    report=[]
    for scene in plan['scenes']:
        if render:
            if scene.get('kind') in ('pronunciation','phonetics'):
                report.append(dict(id=scene['id'],preserved='syllable timing'));continue
            audio=scene.get('audio') or ''
            if plan.get('audio') or not audio or not scene.get('beats') or not audio.lower().endswith('.wav') or any(a.get('clipFrames') for a in scene.get('art',[])):
                report.append(dict(id=scene['id'],preserved='external or no word timing'));continue
            receipt=Path('public')/(audio+'.json')
            if receipt.exists() and json.loads(receipt.read_text(encoding='utf8')).get('processing')=='adaptive-v1':continue
            if not (receipt.parent/'alignment'/(Path(audio).stem+'.json')).exists():
                report.append(dict(id=scene['id'],preserved='missing alignment'));continue
        report.append(prepare(scene,root,override))
    (root/'pacing-report.json').write_text(json.dumps(report,indent=2))
    return report

if __name__=='__main__':
    data=json.load(sys.stdin)
    folder=Path('public')/'adaptive'/hashlib.sha256(json.dumps(data).encode()).hexdigest()[:20]
    report=process(data,folder,render=True)
    for r in report:
        if r.get('preserved') or r.get('unsafePausesSkipped'):print('Review pacing:',r,file=sys.stderr)
    print(json.dumps(data))
