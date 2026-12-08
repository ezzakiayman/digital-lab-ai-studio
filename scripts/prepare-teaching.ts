import {execFileSync} from 'node:child_process';
import {existsSync} from 'node:fs';
import path from 'node:path';
import {timelineSchema} from '../src/lib/timeline';

export function prepareTeachingTimeline(data:unknown){
 const t=timelineSchema.parse(data);
 if(process.env.DIGITAL_LAB_KEEP_TIMING==='1'||t.audio||!t.scenes.some(s=>s.audio&&'beats' in s))return t;
 const win=path.join(process.env.LOCALAPPDATA||'','Programs','Python','Python312','python.exe');
 const python=process.env.DIGITAL_LAB_PYTHON||(existsSync(win)?win:process.platform==='win32'?'python':'python3');
 const result=execFileSync(python,['-X','utf8','-B','scripts/adaptive_pacing.py'],{
  input:JSON.stringify(t),encoding:'utf8',maxBuffer:32*1024*1024,stdio:['pipe','pipe','inherit']
 });
 return timelineSchema.parse(JSON.parse(result));
}
