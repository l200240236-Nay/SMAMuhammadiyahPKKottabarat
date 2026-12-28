"use client";
import {useState} from "react";
import {API} from "../../lib/api";
export default function Form(){
  const [err,setErr]=useState({}),[info,setInfo]=useState(""),[sibuk,setSibuk]=useState(false);
  async function kirim(e){
    e.preventDefault(); const f=e.target; setSibuk(true); setErr({}); setInfo("");
    try{
      const r=await fetch(API+"/api/pesan/",{method:"POST",body:new FormData(f)});
      if(r.ok){f.reset();setInfo("Pesan terkirim.")}
      else if(r.status===400) setErr(await r.json());
      else setInfo(r.status===429?"Terlalu banyak pesan. Coba lagi nanti.":"Pesan gagal dikirim.");
    }catch{setInfo("Server tidak bisa dihubungi.")}
    setSibuk(false);
  }
  return <form onSubmit={kirim}>{["nama","email","subjek","pesan"].map(n=><label key={n}>{n}{n==="pesan"?<textarea name={n} rows="5"/>:<input name={n}/>}<span className="err">{err[n]?.join(" ")}</span></label>)}
    <button disabled={sibuk}>{sibuk?"Mengirim…":"Kirim pesan"}</button><p>{info}</p></form>;
}
