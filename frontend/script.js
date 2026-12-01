"use strict";
const $ = id => document.getElementById(id);
const base = (window.AI_API_URL || "").replace(/\/$/, "");
let ready = false, cameraStream, micStream, context, processor, source, chunks = [], timer;
async function check() {
  try {
    const r = await fetch(base + "/api/health", {signal: AbortSignal.timeout(8000)});
    if (!r.ok || !(await r.json()).ok) throw Error();
    ready = true; $("connection").textContent = "Python AI service connected.";
  } catch { ready = false; $("connection").textContent = "Interface online. Python AI service not connected yet."; }
}
check();
async function send(path, blob, filename) {
  if (!ready) await check();
  if (!ready) throw Error("Python AI service is not connected.");
  const form = new FormData(); form.append("file", blob, filename);
  const r = await fetch(base + path, {method:"POST",body:form,signal:AbortSignal.timeout(45000)});
  if (!r.ok) throw Error("Processing failed (HTTP " + r.status + ").");
  return r.json();
}
$("startCamera").onclick = async () => {
  try {
    cameraStream = await navigator.mediaDevices.getUserMedia({video:true,audio:false});
    $("camera").srcObject = cameraStream; await $("camera").play();
    $("detect").disabled=false; $("stopCamera").disabled=false; $("startCamera").disabled=true;
    $("faceStatus").textContent="Camera ready.";
  } catch(e) { $("faceStatus").textContent=e.message; }
};
$("stopCamera").onclick = () => {
  cameraStream?.getTracks().forEach(t=>t.stop()); $("camera").srcObject=null;
  $("detect").disabled=true; $("stopCamera").disabled=true; $("startCamera").disabled=false;
};
$("detect").onclick = async () => {
  $("detect").disabled=true;
  try {
    const v=$("camera"), c=$("capture");
    if (!v.videoWidth) throw Error("Camera not ready.");
    c.width=Math.min(v.videoWidth,1280); c.height=Math.round(v.videoHeight*c.width/v.videoWidth);
    c.getContext("2d").drawImage(v,0,0,c.width,c.height);
    const blob=await new Promise(resolve=>c.toBlob(resolve,"image/jpeg",0.9));
    $("faceStatus").textContent="Processing image…";
    const data=await send("/api/face",blob,"capture.jpg");
    $("result").src="data:image/jpeg;base64,"+data.image; $("result").hidden=false;
    $("faceStatus").textContent=data.status;
  } catch(e) { $("faceStatus").textContent=e.message; } finally { $("detect").disabled=!cameraStream?.active; }
};
// Capture mono PCM in the browser and encode WAV for Python SpeechRecognition.
function wav(samples, rate) {
  const size=samples.reduce((n,a)=>n+a.length,0), buffer=new ArrayBuffer(44+size*2), view=new DataView(buffer);
  const str=(o,s)=>{for(let i=0;i<s.length;i++)view.setUint8(o+i,s.charCodeAt(i));};
  str(0,"RIFF");view.setUint32(4,36+size*2,true);str(8,"WAVE");str(12,"fmt ");
  view.setUint32(16,16,true);view.setUint16(20,1,true);view.setUint16(22,1,true);
  view.setUint32(24,rate,true);view.setUint32(28,rate*2,true);view.setUint16(32,2,true);
  view.setUint16(34,16,true);str(36,"data");view.setUint32(40,size*2,true);
  let o=44;for(const chunk of samples)for(const s of chunk){view.setInt16(o,Math.max(-1,Math.min(1,s))*32767,true);o+=2;}
  return new Blob([buffer],{type:"audio/wav"});
}
$("record").onclick=async()=>{
  $("record").disabled=true;
  try {
    micStream=await navigator.mediaDevices.getUserMedia({audio:true});
    context=new (window.AudioContext||window.webkitAudioContext)();await context.resume();
    source=context.createMediaStreamSource(micStream);processor=context.createScriptProcessor(4096,1,1);
    chunks=[];processor.onaudioprocess=e=>chunks.push(new Float32Array(e.inputBuffer.getChannelData(0)));
    source.connect(processor);const mute=context.createGain();mute.gain.value=0;processor.connect(mute);mute.connect(context.destination);
    $("stopRecord").disabled=false;$("audioStatus").textContent="Recording… (maximum 15 seconds)";
    timer=setTimeout(()=>$("stopRecord").click(),15000);
  } catch(e){micStream?.getTracks().forEach(t=>t.stop());if(context)await context.close();$("record").disabled=false;$("audioStatus").textContent=e.message;}
};
$("stopRecord").onclick=async()=>{
  clearTimeout(timer);$("stopRecord").disabled=true;
  try {
    const rate=context.sampleRate;processor.disconnect();source.disconnect();micStream.getTracks().forEach(t=>t.stop());await context.close();
    $("audioStatus").textContent="Transcribing…";$("transcript").value="";
    const data=await send("/api/speech",wav(chunks,rate),"recording.wav");$("transcript").value=data.text;$("audioStatus").textContent=data.status;
  } catch(e){$("audioStatus").textContent=e.message;} finally {chunks=[];$("record").disabled=false;}
};
window.addEventListener("pagehide",()=>{cameraStream?.getTracks().forEach(t=>t.stop());micStream?.getTracks().forEach(t=>t.stop());});
