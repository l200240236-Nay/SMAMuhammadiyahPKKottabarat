import Link from "next/link";
export function Kartu({items,dasar}){
  if(!items.length) return <p>Belum tersedia.</p>;
  return <div className="grid">{items.map(x=><Link className="card" key={x.id} href={`/${dasar}/${x.slug}`}>
    {(x.gambar||x.sampul)&&<img src={x.gambar||x.sampul} alt=""/>}<h3>{x.nama||x.judul}</h3><p>{x.ringkasan}</p></Link>)}</div>;
}
export function Acara({items}){
  if(!items.length) return <p>Belum ada agenda.</p>;
  return <ul>{items.map(a=><li key={a.id}><b>{a.nama}</b><br/>{tgl(a.waktu_mulai)}, {a.tempat}<br/>{a.keterangan}</li>)}</ul>;
}
import {tgl} from "./api";
