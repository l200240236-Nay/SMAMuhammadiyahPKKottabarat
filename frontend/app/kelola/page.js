"use client";
import {useState,useEffect} from "react";
import {useRouter} from "next/navigation";
import {API,tgl} from "../../lib/api";
export default function Kelola(){
  const [berita,setBerita]=useState(),[pesan,setPesan]=useState([]),[edit,setEdit]=useState({}),[err,setErr]=useState(""),[hal,setHal]=useState(1),router=useRouter();
  const keluar=()=>{sessionStorage.removeItem("token");router.replace("/masuk")};
  async function api(path,opt={}){
    const t=sessionStorage.getItem("token");
    const r=await fetch(API+"/api/kelola/"+path,{...opt,headers:{Authorization:"Bearer "+t}});
    if(r.status===401||r.status===403){keluar();throw new Error("Sesi berakhir.")}
    if(!r.ok) throw new Error(await r.text());
    return r.status===204?null:r.json();
  }
  async function muat(){
    try{setBerita(await api("berita/?page="+hal));setPesan(await api("pesan/"));setErr("")}catch(e){setErr(e.message)}
  }
  useEffect(()=>{if(sessionStorage.getItem("token"))muat();else router.replace("/masuk")},[hal]);
  const jalan=async f=>{try{await f();await muat()}catch(e){setErr(e.message)}};
  function simpan(e){
    e.preventDefault(); const f=e.target,d=new FormData(f);
    if(!d.get("sampul").size) d.delete("sampul");
    jalan(async()=>{await api(edit.id?`berita/${edit.id}/`:"berita/",{method:edit.id?"PATCH":"POST",body:d});f.reset();setEdit({})});
  }
  if(!berita) return <p>{err||"Memuat…"}</p>;
  return <><h1>Dashboard</h1><button onClick={keluar}>Keluar</button><p className="err">{err}</p>
    <h2>{edit.id?"Ubah berita":"Tambah berita"}</h2>
    <form key={edit.id||"baru"} onSubmit={simpan}><input name="judul" placeholder="Judul" defaultValue={edit.judul} required/><input name="ringkasan" placeholder="Ringkasan" defaultValue={edit.ringkasan}/><textarea name="isi" placeholder="Isi" rows="6" defaultValue={edit.isi} required/><select name="status" defaultValue={edit.status||"draf"}><option value="draf">Draf</option><option value="terbit">Terbit</option></select><input type="file" name="sampul" accept="image/*"/><button>Simpan</button>{edit.id&&<button type="button" onClick={()=>setEdit({})}>Batal</button>}</form>
    <table><tbody>{berita.results.map(b=><tr key={b.id}><td>{b.judul}</td><td>{b.status}</td><td><button onClick={()=>setEdit(b)}>Ubah</button> <button onClick={()=>jalan(()=>api(`berita/${b.id}/`,{method:"DELETE"}))}>Hapus</button></td></tr>)}</tbody></table>
    {berita.previous&&<button onClick={()=>setHal(hal-1)}>Sebelumnya</button>}{berita.next&&<button onClick={()=>setHal(hal+1)}>Berikutnya</button>}
    <h2>Pesan masuk</h2>{pesan.map(p=><div className="card" key={p.id}><b>{p.sudah_dibaca?"":"(belum dibaca) "}{p.subjek}</b><p>{p.nama}, {p.email}, {tgl(p.waktu_kirim)}</p><p>{p.pesan}</p>{!p.sudah_dibaca&&<button onClick={()=>jalan(()=>api(`pesan/${p.id}/dibaca/`,{method:"POST"}))}>Tandai dibaca</button>}</div>)}</>;
}
