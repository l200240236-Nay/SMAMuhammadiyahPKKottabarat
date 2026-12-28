import {get} from "../../lib/api";
export const metadata={title:"Profil",description:"Sejarah, visi, misi, dan pimpinan sekolah."};
export default async function P(){
  const [p,g]=await Promise.all([get("/api/profil/"),get("/api/pengurus/")]);
  return <><h1>Profil</h1><p>{p.tentang}</p><h2>Sejarah</h2><p>{p.sejarah}</p><h2>Visi</h2><p>{p.visi}</p>
    <h2>Misi</h2><ol>{p.misi.split("\n").map(m=><li key={m}>{m}</li>)}</ol>
    <h2>Pimpinan</h2><div className="grid">{g.map(x=><div className="card" key={x.id}>{x.foto&&<img src={x.foto} alt={x.nama}/>}<h3>{x.nama}</h3><p>{x.jabatan}<br/>Periode: {x.periode||"belum tersedia"}</p></div>)}</div></>;
}
