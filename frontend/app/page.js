import {get} from "../lib/api";
import {Kartu,Acara} from "../lib/ui";
export default async function Beranda(){
  const [p,l,b,a]=await Promise.all(["profil","layanan","berita","agenda"].map(x=>get(`/api/${x}/${x==="agenda"?"?waktu=akan-datang":""}`)));
  return <><section className="hero"><h1>{p.nama}</h1><p>{p.tagline}</p>{p.hero&&<img src={p.hero} alt=""/>}</section>
    <div className="grid">{[1,2,3].map(i=><p key={i}><b style={{fontSize:40}}>{p[`angka${i}_nilai`]}</b><br/>{p[`angka${i}_label`]}</p>)}</div>
    <h2>Program unggulan</h2><Kartu items={l.slice(0,3)} dasar="layanan"/>
    <h2>Berita terbaru</h2><Kartu items={b.results.slice(0,3)} dasar="berita"/>
    <h2>Agenda mendatang</h2><Acara items={a.slice(0,3)}/></>;
}
